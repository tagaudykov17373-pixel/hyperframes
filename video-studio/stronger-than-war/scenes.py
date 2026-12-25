import bpy, math, random, os
from mathutils import Vector
from math import sin, cos, pi
random.seed(48)
OUT=os.path.abspath(os.environ.get("OUTPUT","renders"));os.makedirs(OUT,exist_ok=True)
def mat(name,a,b=None,rough=.7,metal=0,scale=5,detail=3,bump=.08,stretch=(1,1,1)):
    m=bpy.data.materials.new(name);m.use_nodes=True
    n=m.node_tree.nodes;l=m.node_tree.links;p=n.get('Principled BSDF')
    p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    p.inputs['Base Color'].default_value=(*a,1)
    if b:
        tex=n.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=scale;tex.inputs['Detail'].default_value=detail
        coord=n.new('ShaderNodeTexCoord');mapping=n.new('ShaderNodeVectorMath');mapping.operation='MULTIPLY';mapping.inputs[1].default_value=stretch;l.new(coord.outputs['Generated'],mapping.inputs[0]);l.new(mapping.outputs[0],tex.inputs['Vector'])
        ramp=n.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].position=.16;ramp.color_ramp.elements[0].color=(*a,1);ramp.color_ramp.elements[1].position=.84;ramp.color_ramp.elements[1].color=(*b,1)
        l.new(tex.outputs['Fac'],ramp.inputs[0]);l.new(ramp.outputs[0],p.inputs['Base Color'])
        bn=n.new('ShaderNodeBump');bn.inputs['Strength'].default_value=.45;bn.inputs['Distance'].default_value=bump;l.new(tex.outputs['Fac'],bn.inputs['Height']);l.new(bn.outputs[0],p.inputs['Normal'])
    return m
def emission(name,color,strength):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;n.clear();o=n.new('ShaderNodeOutputMaterial');e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*color,1);e.inputs[1].default_value=strength;m.node_tree.links.new(e.outputs[0],o.inputs['Surface']);return m
def assign(o,m):o.data.materials.append(m);return o
def cube(name,loc,dim,m,bevel=.02,rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if rot:o.rotation_euler=rot
    if bevel:
        q=o.modifiers.new('Worn edges','BEVEL');q.width=bevel;q.segments=2
        q=o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
    return assign(o,m)
def uv(name,loc,scale,m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,location=loc);o=bpy.context.object;o.name=name;o.scale=scale;assign(o,m)
    for p in o.data.polygons:p.use_smooth=True
    return o
def cyl(name,loc,r,depth,m,rot=None,verts=48):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=depth,location=loc);o=bpy.context.object;o.name=name
    if rot:o.rotation_euler=rot
    assign(o,m);q=o.modifiers.new('Soft rim','BEVEL');q.width=min(.016,r*.10);q.segments=2
    for p in o.data.polygons:p.use_smooth=True
    return o
def torus(name,loc,maj,minor,m,rot=None):
    bpy.ops.mesh.primitive_torus_add(major_segments=64,minor_segments=12,location=loc,major_radius=maj,minor_radius=minor);o=bpy.context.object;o.name=name
    if rot:o.rotation_euler=rot
    assign(o,m)
    for p in o.data.polygons:p.use_smooth=True
    return o
def beam(name,a,b,w,m,d=None):
    a=Vector(a);b=Vector(b);o=cube(name,(a+b)/2,(w,d or w,(a-b).length),m,min(w*.15,.025));o.rotation_mode='QUATERNION';o.rotation_quaternion=(b-a).to_track_quat('Z','Y');return o
def mesh(name,verts,faces,m,smooth=False):
    d=bpy.data.meshes.new(name);d.from_pydata(verts,[],faces);d.update();o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);assign(o,m)
    if smooth:
        for p in d.polygons:p.use_smooth=True
    return o
def cloth(name,center,sx,sy,m,amp=.035,fall=0,phase=0):
    nx=47;ny=33;v=[];f=[]
    for j in range(ny):
      for i in range(nx):
        u=i/(nx-1);w=j/(ny-1);x=(u-.5)*sx;y=(w-.5)*sy
        z=amp*(sin(u*16+w*9+phase)+.48*sin(w*25-u*12)+.35*sin(u*39+w*18))* (0.45+0.55*sin(pi*u))
        z-=fall*(max(0,w-.68)/.32)**1.25
        v.append((center[0]+x,center[1]+y,center[2]+z))
    for j in range(ny-1):
      for i in range(nx-1):
        a=j*nx+i;f.append((a,a+1,a+1+nx,a+nx))
    o=mesh(name,v,f,m,True);o.modifiers.new('Linen thickness','SOLIDIFY').thickness=.006;return o
def lathe(name,loc,profile,m):
    v=[];f=[];N=64
    for r,z in profile:
      for i in range(N):a=2*pi*i/N;v.append((loc[0]+r*cos(a),loc[1]+r*sin(a),loc[2]+z))
    for j in range(len(profile)-1):
      for i in range(N):a=j*N+i;b=j*N+(i+1)%N;f.append((a,b,b+N,a+N))
    return mesh(name,v,f,m,True)
def light(name,typ,loc,color,power,target=None,size=1):
    d=bpy.data.lights.new(name,typ);d.color=color;d.energy=power
    if typ=='AREA':d.shape='DISK';d.size=size
    if typ=='POINT':d.shadow_soft_size=size
    o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=loc
    if target:o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
    return o
def setup(name,warm=False):
    global S,wood,wood2,stone,mud,linen,linen2,iron,brass,ceramic,flame
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
    for m in list(bpy.data.materials):
      if m.users==0:bpy.data.materials.remove(m)
    S=bpy.context.scene
    S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=18;S.cycles.use_denoising=True;S.cycles.adaptive_threshold=.09;S.cycles.max_bounces=5;S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=2;S.cycles.transparent_max_bounces=4
    S.render.resolution_x=720;S.render.resolution_y=1280;S.render.resolution_percentage=100;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGB'
    S.render.threads_mode='FIXED';S.render.threads=4
    S.world.use_nodes=True;S.world.node_tree.nodes['Background'].inputs[0].default_value=(.24,.32,.40,1) if not warm else (.34,.28,.20,1);S.world.node_tree.nodes['Background'].inputs[1].default_value=.25 if not warm else .43
    try:S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
    except:pass
    S.view_settings.exposure=.5
    wood=mat('Weathered oak',(.038,.019,.010),(.30,.16,.070),.78,scale=7,bump=.055,stretch=(1.1,8,2))
    wood2=mat('Wood end grain',(.07,.035,.017),(.33,.21,.115),.72,scale=12,bump=.04,stretch=(3,5,1))
    stone=mat('Limestone, soot and chips',(.078,.087,.088),(.39,.36,.29),.9,scale=8,bump=.15)
    mud=mat('Wet clay',(.025,.028,.022),(.17,.13,.083),.88,scale=8,bump=.17)
    linen=mat('Unbleached woven linen',(.33,.30,.23),(.86,.80,.62),.93,scale=125,bump=.018,stretch=(1,1,1))
    linen2=mat('Old coarse brown canvas',(.115,.087,.045),(.46,.37,.22),.96,scale=80,bump=.023)
    iron=mat('Forged black iron',(.032,.035,.032),(.14,.11,.08),.53,.76,scale=24,bump=.016)
    brass=mat('Oxidized brass',(.12,.063,.021),(.57,.34,.09),.31,.86,scale=16,bump=.014)
    ceramic=mat('Earthenware',(.23,.115,.045),(.52,.30,.13),.45,scale=22,bump=.015)
    flame=emission('Flame',(1,.35,.035),5)
def ground(z=-.06):cube('Earth',(0,1,z-.15),(30,40,.3),mud,.015)
def rocks(count=80,extent=5):
    for i in range(count):
      x=random.uniform(-extent,extent);y=random.uniform(-extent,extent*2);r=random.uniform(.035,.18)
      if abs(x)<.65 and y<1:continue
      uv('Rubble',(x,y,r*.15),(r*random.uniform(1,2),r,r*.55),stone)
def camera(loc,at,lens=45,fstop=3.5,focus=None):
    d=bpy.data.cameras.new('Cinema');o=bpy.data.objects.new('Cinema',d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(at)-o.location).to_track_quat('-Z','Y').to_euler();d.lens=lens;d.sensor_width=36;d.sensor_fit='HORIZONTAL';d.dof.use_dof=True;d.dof.focus_distance=(Vector(focus or at)-o.location).length;d.dof.aperture_fstop=fstop;S.camera=o;return o
def lantern(x,y,z,scale=1):
    s=scale;defn=lambda a,b,c:(x+a*s,y+b*s,z+c*s)
    cyl('Lamp bottom',defn(0,0,.03),.17*s,.06*s,brass);cyl('Oil reservoir',defn(0,0,.09),.14*s,.10*s,iron)
    for i in range(6):
        a=i*pi/3;beam('Iron cage',defn(.13*cos(a),.13*sin(a),.1),defn(.105*cos(a),.105*sin(a),.43),.013*s,iron)
    cyl('Lamp top',defn(0,0,.44),.15*s,.045*s,iron);lathe('Lamp cap',defn(0,0,.46),[(.15*s,0),(.09*s,.08*s),(.055*s,.10*s),(.01*s,.10*s)],brass)
    torus('Loop',defn(0,0,.60),.067*s,.009*s,iron,(pi/2,0,0));uv('Flame',defn(0,0,.18),(.028*s,.024*s,.08*s),flame);light('Lamp flame','POINT',defn(0,0,.22),(1,.48,.12),22*s,size=.045*s)
def roll(x,y,z,length=.27,r=.075,rot=0):
    o=cyl('Linen roll',(x,y,z),r,length,linen,(pi/2,0,rot))
    # tightly wound edges, rings on either end
    for side in (-1,1):
      dx=-sin(rot)*length*.5*side;dy=cos(rot)*length*.5*side
      for i in range(1,6):torus('Layer of fabric',(x+dx,y+dy,z),r*i/6,.0018,linen2,(pi/2,0,rot))
def jug(x,y,z,s=1):
    lathe('Water jug',(x,y,z),[(0,0),(.12*s,0),(.16*s,.06*s),(.18*s,.15*s),(.16*s,.25*s),(.08*s,.34*s),(.08*s,.42*s),(.105*s,.44*s),(.105*s,.46*s),(.075*s,.46*s),(.065*s,.42*s),(.065*s,.35*s)],ceramic)
    torus('Pitcher handle',(x+.17*s,y,z+.27*s),.115*s,.022*s,ceramic,(pi/2,0,0))
def barrel(x,y,z,r=.25,h=.64):
    lathe('Water cask',(x,y,z),[(0,0),(.89*r,0),(r,.25*h),(1.04*r,.5*h),(r,.75*h),(.89*r,h),(0,h)],wood2)
    for f in (.1,.30,.7,.9):torus('Cask iron band',(x,y,z+h*f),r*(.94+.08*sin(pi*f)),.022,iron)
    for a in range(18):
      t=a*pi/9;beam('Stave',(x+.91*r*cos(t),y+.91*r*sin(t),z+.025),(x+.91*r*cos(t),y+.91*r*sin(t),z+h-.025),.012,wood2)
def wheel(x,y,z,r=.58):
    rot=(0,pi/2,0);torus('Wood rim',(x,y,z),r,.065,wood2,rot);torus('Iron tyre',(x,y,z),r+.049,.025,iron,rot);cyl('Wheel hub',(x,y,z),.13,.30,wood,rot);cyl('Iron axle',(x,y,z),.064,.34,iron,rot)
    for a in range(12):
      t=a*pi/6;beam('Wheel spoke',(x,y+.10*cos(t),z+.10*sin(t)),(x,y+(r-.048)*cos(t),z+(r-.048)*sin(t)),.055,wood2,.04)
def cart(x=0,y=0):
    z=.84
    for k in range(9):cube('Cart floor',(x+(k-4)*.14,y,z),( .135,2.0,.085),wood,.015)
    for side in (-1,1):
      for i in range(3):cube('Cart side',(x+side*.66,y,z+.11+i*.15),(.067,2,.14),wood2,.013)
      for q in (-.9,0,.9):cube('Cart brace',(x+side*.70,y+q,z+.25),(.10,.09,.63),wood,.015)
      for q in (-.60,.60):wheel(x+side*.80,y+q,.64)
    for side in (-1,1):beam('Wooden shaft',(x+side*.48,y+1,z),(x+side*.39,y+2.55,.65),.11,wood)
    barrel(x-.27,y-.30,z+.06,.22,.59);barrel(x+.25,y-.40,z+.06,.20,.53)
    cloth('Cart linen',(x+.17,y+.40,z+.18),.70,.96,linen,.05,.16,2)
    for i in range(5):roll(x-.32+i*.16,y+.43,z+.25,.24,.055,.10*i)
def wall(x,y,h,width,side=1):
    for j in range(int(h/.29)):
      for i in range(int(width/.48)):
        xx=x+(i-.5*int(width/.48))*.49+(j%2)*.24
        if j>h/.29-2 and random.random()<.25:continue
        if j in range(3,8) and abs(xx-x)<.48:continue
        cube('Chipped stone block',(xx,y,.145+j*.29),(.47, .39+random.random()*.06,.277),stone,.035, (random.uniform(-.015,.015),0,random.uniform(-.02,.02)))
def table():
    for k in range(9):cube('Table plank',((k-4)*.18,0,.94),(.175,1.34,.075),wood,.014)
    for x in (-.68,.68):
      for y in (-.53,.53):cube('Table leg',(x,y,.45),(.12,.12,.87),wood,.025)
def basin(x,y,z,s=1):
    lathe('Hammered wash basin',(x,y,z),[(0,0),(.13*s,0),(.26*s,.035*s),(.34*s,.12*s),(.36*s,.15*s),(.35*s,.17*s),(.32*s,.14*s),(.24*s,.055*s),(0,.035*s)],brass)
    water=mat('Water',(.038,.054,.047),None,.12,.38)
    cyl('Water surface',(x,y,z+.085*s),.27*s,.006,water)
def tent():
    for y in (-1.7,1.7):beam('Tent post',(0,y,0),(0,y,2.75),.11,wood2)
    beam('Ridge pole',(0,-1.9,2.65),(0,1.9,2.65),.085,wood2)
    for side in (-1,1):
      v=[];f=[];nx=35;ny=31
      for j in range(ny):
        for i in range(nx):
          u=i/(nx-1);w=j/(ny-1);v.append((side*(u*1.95),-1.95+3.9*w,2.66-2.27*u+.055*sin(w*28)*sin(pi*u)))
      for j in range(ny-1):
        for i in range(nx-1):a=j*nx+i;f.append((a,a+1,a+1+nx,a+nx))
      o=mesh('Canvas shelter',v,f,linen2,True);o.modifiers.new('Canvas thickness','SOLIDIFY').thickness=.009
    for x in (-1.94,1.94):
      for y in (-1.8,1.8):beam('Rope',(x,y,.39),(x*1.22,y*1.16,.02),.013,linen2)
def bed(x,y):
    for a in (-.38,.38):
      for b in (-.91,.91):cube('Cot leg',(x+a,y+b,.30),(.085,.085,.59),wood,.02)
    cube('Cot frame',(x,y,.58),(.82,2,.12),wood,.025)
    cube('Mattress',(x,y,.67),(.78,1.94,.13),linen2,.06)
    cloth('Folded bedding',(x,y,.75),.89,1.96,linen,.075,.22,1)
    uv('Pillow',(x,y+.65,.79),(.34,.25,.09),linen)
def render(name,loc,at,lens=45,fstop=3.5,focus=None):
    cam=camera(loc,at,lens,fstop,focus);S.render.filepath=os.path.join(OUT,name+'.png');bpy.ops.render.render(write_still=True)
    # Store scene camera and all geometry for reproducibility.
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,name+'.blend'),compress=True)
    print('RENDERED',name,flush=True)
# 1. Ruined street, a lone lamp, passage from cold night.
setup('street');ground()
for k in range(5):
    y=2+k*2.35;h=2.5+random.random()*1.8
    for side in (-1,1):
      # walls along corridor, stone masonry
      for j in range(int(h/.32)):
        for i in range(5):
          if (i==2 and j in range(3,7)) or (j>int(h/.32)-3 and random.random()<.22):continue
          cube('Street masonry',(side*(2.15+.09*sin(k)),y+i*.47,.155+j*.32),(.38,.45,.30),stone,.035,(0,0,random.uniform(-.017,.017)))
      beam('Broken rafter',(side*2.2,y+.2,h*.65),(side*.7,y+.8,h*.80),.13,wood)
for j in range(27):
  for i in range(7):
    x=(i-3)*.51+(.23 if j%2 else 0);y=-3+j*.52
    cube('Paving stone',(x,y,.025),(.48,.49,.10),stone,.045,(0,random.uniform(-.04,.04),random.uniform(-.03,.03)))
rocks(85,3);cube('Fallen timber',(-1.35,1.05,.20),(.24,1.95,.23),wood,.035,(0,.07,-.35));lantern(-.65,.3,.11,1.1)
light('Cold moon','AREA',(0,2,7),(.50,.68,1),1150,(0,2,0),7)
light('Horizon','AREA',(0,12,2.4),(1,.53,.26),1850,(0,1,1),5)
render('01_street',(0,-2.3,.83),(-.10,3.8,.78),32,3.0,(-.65,.3,.45))
# 2. The carriage arrives on the road: detailed moving object symbolism.
setup('cart');ground();rocks(90,4);cart()
for i in range(38):
  x=random.choice([-1,1])*random.uniform(1.7,5);y=random.uniform(-4,7)
  beam('Dry stem',(x,y,0),(x+.05*sin(i),y+.07,.18+random.random()*.25),.014,linen2)
light('Overcast sky','AREA',(-3,1,6),(.61,.76,1),850,(0,0,.7),6)
light('Rim','AREA',(2,3,3),(1,.64,.34),650,(0,0,.8),4)
render('02_cart',(2.4,-3.3,1.35),(0,0,.85),42,4.0,(.8,-.6,.65))
# 3. Low wheel detail, a distinct cinematic angle.
render('03_wheel',(1.78,-1.25,.43),(.79,-.56,.63),52,2.8,(.8,-.6,.64))
# 4. Cloth and water, symbolic decision.
setup('linen',True);ground();table();cloth('Broad linen sheet',(0,.05,.995),1.35,1.15,linen,.023,.24,1.9);jug(-.40,.25,1.01,1.15);basin(.30,.09,1.03,.82);lantern(-.48,-.41,1.03,.65)
for i in range(6):
    roll(-.12+i*.14,-.38+random.uniform(-.04,.06),1.10,.22,.049,random.uniform(-.4,.4))
light('Window','AREA',(-1.6,1.0,3.2),(.56,.73,1),480,(0,0,1),2)
light('Golden bounce','AREA',(2,-.6,1.8),(1,.68,.39),150,(0,0,1),1.7)
render('04_linen',(1.07,-1.52,1.62),(0,-.10,1.06),54,3.2,(0,-.3,1.09))
# 5. Macro of water and dressings.
render('05_water',(.63,-.52,1.70),(.26,.07,1.13),64,2.6,(.30,.09,1.13))
# 6. Interior field shelter, no invented portrait or graphic violence.
setup('shelter',True);ground();tent();bed(-.93,.25);bed(.92,.44)
for x in (-.9,.9):
  cube('Low stool',(x,-1.0,.31),(.36,.36,.10),wood,.03)
  for a in (-.14,.14):
    for b in (-.14,.14):cube('Stool leg',(x+a,-1+b,.13),(.06,.06,.27),wood,.01)
jug(-.9,-1.0,.37,.72);basin(.92,-1.0,.37,.53);lantern(0,1.40,.15,1.0)
light('Dawn through opening','AREA',(0,-3.0,2.1),(1,.76,.45),1000,(0,1.2,.75),3.7)
light('Canvas skylight','AREA',(0,1.4,4),(.58,.72,1),450,(0,0,0),4)
render('06_shelter',(0,-2.55,1.42),(.05,1.0,1.02),35,4.0,(.7,.1,.76))
# 7. Bedsheet close-up, soft warm light instead of harm.
render('07_cot',(.45,-1.03,1.13),(.92,.42,.76),50,2.8,(.92,.1,.76))
# 8. The lamp, a leitmotif, and dawn beyond a doorway.
setup('final',True);ground()
for x in (-1.65,1.65):
  for j in range(10):
    for i in range(4):cube('Doorway stone',(x+(i-1.5)*.49,1.6,.15+j*.30),(.47,.43,.28),stone,.033)
for j in range(5):
  cube('Door lintel',(0,1.60,2.75+j*.20),(2.8,.45,.18),stone,.03)
for i in range(12):cube('Floorboard',((i-5.5)*.27,0,.02),(.26,5,.07),wood,.02)
cube('Small rough ledge',(-.48,.20,.64),(.66,.62,.13),wood,.023)
lantern(-.48,.20,.71,1.15);cloth('Linen by the lamp',(-.43,.18,.79),.59,.48,linen,.02,.1)
for i in range(26):
  x=random.uniform(-3,3);y=random.uniform(3,9);uv('Far hill stones',(x,y,-.02),(random.uniform(.3,.9),.7,.15),stone)
light('Dawn','AREA',(0,6,2.2),(1,.72,.35),2200,(0,-1,1),5)
light('Soft cold fill','AREA',(-3,-1,3),(.48,.65,1),350,(0,1,1),4)
render('08_light',(0,-2.1,1.08),(-.20,1.7,1.11),35,2.8,(-.48,.2,1.0))
print('ALL RENDERS FINISHED',flush=True)

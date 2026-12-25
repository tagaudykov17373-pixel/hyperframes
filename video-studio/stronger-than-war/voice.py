import os,torch,soundfile as sf
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
torch.set_num_threads(4)
torch.manual_seed(48)
model=ChatterboxMultilingualTTS.from_pretrained(device="cpu",t3_model="v3")
phrases=["Война оставляет после себя тишину. Но иногда эту тишину нарушает один человек.","В тысяча восемьсот пятьдесят четвёртом году Дарья Михайлова продала имущество и купила лошадь с повозкой.","Вместо оружия — чистая ткань, вода и хлеб.","Она помогала раненым, когда помощь была нужна больше всего.","В ноябре её наградили золотой медалью «За усердие».","Но главное осталось не в наградах. В том, что она не прошла мимо."]
os.makedirs("narration",exist_ok=True)
for i,t in enumerate(phrases):
 with torch.inference_mode():
  wav=model.generate(t,language_id="ru",exaggeration=[.40,.32,.45,.43,.32,.45][i],cfg_weight=.40,temperature=.60)
 sf.write(f"narration/phrase_{i}.wav",wav.squeeze().cpu().numpy(),model.sr)
 print(i,wav.shape,flush=True)

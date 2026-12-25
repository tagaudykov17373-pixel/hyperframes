import os, torch, soundfile as sf
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
torch.set_num_threads(4)
torch.manual_seed(48)
model=ChatterboxMultilingualTTS.from_pretrained(device="cpu",t3_model="v3")
phrases=[
"Тысяча восемьсот пятьдесят четвёртый год. Севастополь охвачен войной.",
"Потеряв отца, юная Даша продала своё имущество,",
"приобрела перевязочные материалы и превратила обычную повозку в передвижной пункт помощи.",
"Среди дыма и разрухи она спасала раненых, перевязывала их и возвращала им надежду.",
"Защитники города называли её Дашей Севастопольской.",
"За своё самоотверженное служение она была удостоена золотой медали «За усердие».",
"Её история стала символом мужества, сострадания и милосердия."
]
os.makedirs("voice",exist_ok=True)
for i,text in enumerate(phrases):
    with torch.inference_mode():
        wav=model.generate(text,language_id="ru",exaggeration=[.45,.52,.42,.55,.42,.43,.55][i],cfg_weight=.35,temperature=.7)
    sf.write(f"voice/phrase_{i}.wav",wav.squeeze().cpu().numpy(),model.sr)
    print(i,wav.shape,flush=True)

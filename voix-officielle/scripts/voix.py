from pathlib import Path
import argparse,sys,subprocess,wave,tempfile
A=Path(__file__).resolve().parents[1]/'assets'
profiles={'fluide':(1.065,.40,.19),'pose':(1.10,.48,.34),'ouverture':(1.11,.63,.72),'conclusion':(1.105,.45,.38)}
ap=argparse.ArgumentParser()
ap.add_argument('sortie',type=Path)
ap.add_argument('--texte',required=True,type=Path,help='UTF-8, une phrase par ligne, Ã©ventuellement profil|texte')
ap.add_argument('--profil',choices=profiles,default='fluide')
ap.add_argument('--pause',type=int,default=350)
args=ap.parse_args()
if args.sortie.suffix.lower()!='.wav' or args.sortie.exists() or args.pause<0:ap.error('Indiquer un nouveau fichier WAV et une pause positive ou nulle.')
with tempfile.TemporaryDirectory() as tmp:
    files=[]
    sys.path.insert(0,str(A/'runtime'))
    from piper import PiperVoice,SynthesisConfig
    voice=PiperVoice.load(str(A/'fr_FR-siwis-medium.onnx'))
    for line in args.texte.read_text(encoding='utf-8-sig').splitlines():
        if not line.strip():continue
        key,txt=line.split('|',1) if '|' in line else (args.profil,line)
        if key not in profiles or not txt.strip():ap.error('Ligne ou profil invalide : '+line)
        length,noise,width=profiles[key]
        f=Path(tmp)/f'{len(files)}.wav'
        with wave.open(str(f),'wb') as out:
            voice.synthesize_wav(txt.strip(),out,syn_config=SynthesisConfig(length_scale=length,noise_scale=noise,noise_w_scale=width))
        files.append(f)
    if not files:ap.error('Texte vide')
    with wave.open(str(Path(tmp)/'voix.wav'),'wb') as dst:
        dst.setparams((1,2,22050,0,'NONE',''))
        for i,file in enumerate(files):
            at=dst.tell()+round(args.pause*22.05) if i else 0
            with wave.open(str(file),'rb') as src:
                if src.getparams()[:3]!=(1,2,22050):raise ValueError(file)
                dst.writeframes(bytes(2*max(0,at-dst.tell())))
                dst.writeframes(src.readframes(src.getnframes()))
    fx='aresample=48000,highpass=f=78,equalizer=f=220:t=q:w=1:g=1.6,equalizer=f=4300:t=q:w=1:g=-1.4,loudnorm=I=-17:TP=-2.5:LRA=7,aresample=48000,pan=stereo|c0=c0|c1=c0'
    subprocess.run(['ffmpeg','-n','-v','error','-i',str(Path(tmp)/'voix.wav'),'-af',fx+(',apad=whole_dur=25' if not args.texte else ''),'-c:a','pcm_s16le',str(args.sortie)],check=True)

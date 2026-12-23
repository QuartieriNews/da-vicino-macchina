"""live.py <modello> <voce> <uscita.wav> <file istruzioni> <file battute>: fa dire le battute a un modello Live (audio nativo)"""
import asyncio,sys,os,wave,json
from google import genai
from google.genai import types
M,V,O,I,T=sys.argv[1:6]; key=open(os.path.expanduser("~/.config/davicino/gemini.key")).read().strip()
c=genai.Client(api_key=key,http_options={"api_version":"v1alpha" if "alpha" in sys.argv else "v1beta"})
cfg=types.LiveConnectConfig(response_modalities=["AUDIO"],system_instruction=open(I).read(),output_audio_transcription={},speech_config=types.SpeechConfig(voice_config=types.VoiceConfig(prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=V))))
async def go():
    a=b"";tr="";u=None
    async with c.aio.live.connect(model=M,config=cfg) as s:
        await s.send_client_content(turns=types.Content(role="user",parts=[types.Part(text=open(T).read())]),turn_complete=True)
        async for m in s.receive():
            if m.data: a+=m.data
            if m.server_content and m.server_content.output_transcription: tr+=m.server_content.output_transcription.text or ""
            if m.usage_metadata: u=m.usage_metadata
    w=wave.open(O,"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(a); w.close()
    print(M,V,round(len(a)/48000,1),"s |",tr,"| token",getattr(u,"prompt_token_count",None),getattr(u,"response_token_count",None))
asyncio.run(asyncio.wait_for(go(),90))

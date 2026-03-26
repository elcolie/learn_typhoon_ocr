import os
from elevenlabs.client import ElevenLabs
from elevenlabs.play import play
from dotenv import load_dotenv

load_dotenv()


client = ElevenLabs(
    api_key=os.environ["ELEVENLABS_API_KEY"]
)

audio = client.text_to_speech.convert(
    text="ขุนนางชราตายด้วยสาเหตุปริศนา",
    voice_id="brM9iIbwDREZaWL8luun",
    model_id="eleven_multilingual_v2",
    output_format="mp3_44100_128",
)

play(audio)

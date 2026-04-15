from gtts import gTTS
from pydub import AudioSegment
import os


os.makedirs("static", exist_ok=True)

def change_pitch(sound, pitch_factor):
    new_sample_rate = int(sound.frame_rate * (2.0 ** pitch_factor))
    return sound._spawn(sound.raw_data, overrides={
        "frame_rate": new_sample_rate
    }).set_frame_rate(sound.frame_rate)


def get_audio_params(text, emotion, intensity):

   
    exclamations = text.count("!")
    question_marks = text.count("?")
    caps_ratio = sum(1 for c in text if c.isupper()) / max(len(text), 1)
    word_count = len(text.split())

    
    speed = 1.0
    pitch = 0.0
    volume = 0.0

   
    if emotion in ["joy", "happy"]:
        speed += 0.4 * intensity
        pitch += 0.3 * intensity
        volume += 3 + (5 * intensity)

    elif emotion == "anger":
        speed += 0.2 * intensity
        pitch += 0.1 * intensity
        volume += 4 + (6 * intensity)

    elif emotion == "sadness":
       speed -= 0.4 * intensity
       pitch -= 0.3 * intensity
       volume -= 0.7 + (2 * intensity)

    elif emotion == "fear":
        speed += 0.15 * intensity
        pitch += 0.05 * intensity
        volume -= 1

    # TEXT MODULATION
    speed += 0.05 * exclamations
    pitch += 0.2 * caps_ratio
    volume += 0.5 * exclamations

    if question_marks > 0:
        pitch += 0.1

    if word_count > 20:
        speed -= 0.1

    # CLAMP VALUES
    speed = max(0.6, min(speed, 2.0))
    pitch = max(-0.5, min(pitch, 0.5))
    volume = max(-5, min(volume, 10))

    return {
        "speed": speed,
        "pitch": pitch,
        "volume": volume
    }


def generate_audio(text, emotion, intensity):

    temp_path = "static/temp.mp3"
    output_path = "static/output.mp3"

  
    tts = gTTS(text)
    tts.save(temp_path)

    sound = AudioSegment.from_file(temp_path)

    
    params = get_audio_params(text, emotion, intensity)

    try:
        if params["speed"] > 0:
            sound = sound.speedup(playback_speed=params["speed"])
    except:
        pass

    
    sound = change_pitch(sound, params["pitch"])

    
    sound = sound + params["volume"]

  
    sound.export(output_path, format="mp3")

    if os.path.exists(temp_path):
        os.remove(temp_path)

    return {
        "audio_path": output_path,
        "speed": params["speed"],
        "pitch": params["pitch"],
        "volume": params["volume"]
    }
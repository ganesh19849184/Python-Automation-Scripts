import os
from gtts import gTTS
import re

# Folder containing VTT files
vtt_folder = "vtt"

# Output folder for audio files (optional)
audio_folder = "audio_output"

# Define language and speaker (optional)
language = "en"
speaker = "female"  # Can be "male" or "female"

# Create the output folder if it doesn't exist
if not os.path.exists(audio_folder):
    os.makedirs(audio_folder)

# Loop through all files in the VTT folder
for filename in os.listdir(vtt_folder):
    if filename.endswith(".vtt"):
        # Get file path and base name
        vtt_file = os.path.join(vtt_folder, filename)
        base_name = os.path.splitext(filename)[0]

        # Read the VTT file contents
        with open(vtt_file, "r") as f:
            vtt_text = f.read()

        # Extract timestamps and dialogue from the VTT text
        dialogues = []
        for line in vtt_text.splitlines():
            if line.startswith("00:"):  # Timestamp line
                continue
            else:  # Dialogue line
                dialogues.append(line)

        # Concatenate dialogues without timestamps
        text_to_speak = "\n".join(dialogues)

        # Remove extra line breaks and unwanted characters
        text_to_speak = re.sub(r"[\n\r]+", "\n", text_to_speak)
        text_to_speak = re.sub(r"[<>{}]", "", text_to_speak)

        # Convert text to speech using gTTS
        speech = gTTS(text=text_to_speak, lang=language, slow=False)

        # Save the audio file
        audio_file = os.path.join(audio_folder, f"{base_name}.mp3")
        speech.save(audio_file)

        print(f"Converted '{vtt_file}' to audio: '{audio_file}'")

print("Finished converting all VTT files to audio!")
import subprocess
import os


class TextToSpeech:

    def __init__(self):

        # path to the voice model
        self.model_path = os.path.join(
            "voices",
            "en_US-lessac-medium.onnx"
        )

        self.output_file = "aura_output.wav"

    def speak(self, text):

        if not text:
            return

        # generate speech using piper
        subprocess.run(
            [
                "piper",
                "--model",
                self.model_path,
                "--output_file",
                self.output_file
            ],
            input=text.encode("utf-8")
        )

        # play the generated audio
        subprocess.run(
            [
                "powershell",
                "-c",
                f'(New-Object Media.SoundPlayer "{self.output_file}").PlaySync();'
            ]
        )
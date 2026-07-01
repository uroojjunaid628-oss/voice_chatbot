import asyncio
import edge_tts
import pygame
import os

VOICE = "en-US-AriaNeural"


async def async_speak(text):
    output_file = "response.mp3"

    communicate = edge_tts.Communicate(
        text=text,
        voice=VOICE
    )

    await communicate.save(output_file)

    print("Speaking...")

    pygame.mixer.init()
    pygame.mixer.music.load(output_file)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        await asyncio.sleep(0.1)

    pygame.mixer.quit()

    os.remove(output_file)

    print("Done Speaking")


def speak(text):
    asyncio.run(async_speak(text))

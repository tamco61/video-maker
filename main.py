import ffmpeg

ffmpeg.input("data/input.mp4").output("output.mp4", vcodec="libx264", acodec="aac").run()

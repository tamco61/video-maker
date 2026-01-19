import ffmpeg


def concat_and_save(video_paths: list, output_path: str) -> None:
    """Объединяет несколько видео файлов без перекодирования"""
    try:
        # Создаем файл списка для конкатенации
        with open('concat_list.txt', 'w', encoding='utf-8') as f:
            for video_path in video_paths:
                f.write(f"file '{video_path}'\n")

        # Объединяем видео
        (
            ffmpeg
            .input('concat_list.txt', format='concat', safe=0)
            .output(output_path, c='copy')
            .run(overwrite_output=True)
        )

        print(f"Видео объединены в: {output_path}")

    except Exception as e:
        print(f"Ошибка: {e}")

    finally:
        # Удаляем временный файл
        import os
        if os.path.exists('concat_list.txt'):
            os.remove('concat_list.txt')


def concat_with_reencode(video_paths: list, output_path: str) -> None:
    try:
        inputs = [ffmpeg.input(path) for path in video_paths]

        video_streams = [inp.video for inp in inputs]
        audio_streams = [inp.audio for inp in inputs]

        video_stream, audio_stream = ffmpeg.concat(
            *[item for pair in zip(video_streams, audio_streams) for item in pair],
            v=1, a=1
        )

        (
            ffmpeg
            .output(video_stream, audio_stream, output_path,
                    vcodec='libx264',
                    acodec='aac',
                    preset='medium',
                    crf=23)
            .run(overwrite_output=True)
        )

        print(f"Видео объединены в: {output_path}")

    except Exception as e:
        print(f"Ошибка: {e}")
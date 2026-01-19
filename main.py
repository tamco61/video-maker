import liba


def main():
    # Простое использование
    video_files = ["data/input.mp4", "data/input.mp4"]
    output_path = "data/output.mp4"

    # Быстрое объединение (если видео совместимы)
    liba.concat_and_save(video_files, output_path)

    # Или с перекодированием
    # liba.concat_with_reencode(video_files, output_path)


if __name__ == '__main__':
    main()
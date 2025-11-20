from abc import ABC, abstractmethod

class MediaPlayer(ABC):
    @abstractmethod
    def play(self, audio_type, filename):
        pass

class AdvancedMediaPlayer(ABC):
    @abstractmethod
    def play_vlc(self, filename):
        pass

    @abstractmethod
    def play_mp4(self, filename):
        pass


# Конкретные адаптируемые классы
class VlcPlayer(AdvancedMediaPlayer):
    def play_vlc(self, filename):
        return f"Воспроизведение VLC файла: {filename}"

    def play_mp4(self, filename):
        pass


class Mp4Player(AdvancedMediaPlayer):
    def play_vlc(self, filename):
        pass

    def play_mp4(self, filename):
        return f"Воспроизведение MP4 файла: {filename}"

class MediaAdapter(MediaPlayer):
    def __init__(self, audio_type):
        if audio_type == "vlc":
            self.advanced_player = VlcPlayer()
        elif audio_type == "mp4":
            self.advanced_player = Mp4Player()

    def play(self, audio_type, filename):
        if audio_type == "vlc":
            return self.advanced_player.play_vlc(filename)
        elif audio_type == "mp4":
            return self.advanced_player.play_mp4(filename)

class AudioPlayer(MediaPlayer):
    def play(self, audio_type, filename):
        if audio_type == "mp3":
            return f"Воспроизведение MP3 файла: {filename}"
        elif audio_type in ["vlc", "mp4"]:
            adapter = MediaAdapter(audio_type)
            return adapter.play(audio_type, filename)
        else:
            return f"Не поддерживаемый формат: {audio_type}"

def test_adapter():
    print("\n6. Адаптер (Adapter)")

    player = AudioPlayer()
    print(player.play("mp3", "song.mp3"))
    print(player.play("mp4", "movie.mp4"))
    print(player.play("vlc", "film.vlc"))
    print(player.play("avi", "video.avi"))
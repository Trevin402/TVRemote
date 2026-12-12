# Starting code: Lab 12 Television class.
# ChatGPT assisted with the original class and provided
# additional getter methods.

from builtins import bool, int


class Television:
    MIN_VOLUME = 0
    MAX_VOLUME = 100
    MIN_CHANNEL = 1
    MAX_CHANNEL = 9

    def __init__(self) -> None:
        """Initialize the television with its deafult settings."""
        self.__status = False
        self.__muted = False
        self.__volume = Television.MIN_VOLUME
        self.__channel = Television.MIN_CHANNEL

    def power(self)-> None:
        """Turn the television on or off."""
        if self.__status == False:
            self.__status = True
        else:
            self.__status = False

    def mute(self)-> None:
        """Mute or unmute the television when its on"""
        if self.__status == True :
            if self.__muted == False:
                self.__muted = True
            else :
                self.__muted = False

    def channel_up(self)-> None:
        """Increase the television when its on"""
        if self.__status == True :
            if self.__channel == Television.MAX_CHANNEL :
                self.__channel = Television.MIN_CHANNEL
            else :
                self.__channel += 1

    def channel_down(self)-> None:
        """Decrease the television when its on"""
        if self.__status == True :
            if self.__channel == Television.MIN_CHANNEL :
                self.__channel = Television.MAX_CHANNEL
            else :
                self.__channel -= 1

    def volume_up(self)-> None:
        """Increase the television when its on"""
        if self.__status == True :
            self.__muted = False
            if self.__volume < Television.MAX_VOLUME :
                self.__volume += 1

    def volume_down(self)-> None:
        """Decrease the television when its on"""
        if self.__status == True :
            self.__muted = False
            if self.__volume > Television.MIN_VOLUME :
                self.__volume -= 1
    def get_status(self) -> bool:
        """Return the power status."""
        return self.__status
    def get_volume(self) -> int:
        """Return the current volume."""
        if self.__status == True :
            return self.__volume
        return self.__volume
    def get_channel(self) -> int:
        """Return the current channel."""
        return self.__channel

    def set_channel(self, channel: int) -> None:
        """Change directly to a selected channel."""
        if self.__status == True:
            if Television.MIN_CHANNEL <= channel <= Television.MAX_CHANNEL:
                self.__channel = channel
    def __str__(self) -> str:
        """Return the television's current status,channel and volume."""
        if self.__muted == True :
            volume = 0
        else :
            volume = self.__volume
        return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {volume}'
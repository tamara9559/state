from __future__ import annotations
from abc import ABC, abstractmethod


class State(ABC):
    """Interfaz del estado: define operaciones que dependen del estado."""
    
    @abstractmethod
    def play(self, context: "Player") -> None:
        pass

    @abstractmethod
    def pause(self, context: "Player") -> None:
        pass

    @abstractmethod
    def stop(self, context: "Player") -> None:
        pass


class Stopped(State):
    def play(self, context: "Player") -> None:
        print("Stopped -> play(): comenzando reproducción...")
        context.change_state(Playing())
        context.start_playback()

    def pause(self, context: "Player") -> None:
        print("Stopped -> pause(): No hay nada que pausar.")

    def stop(self, context: "Player") -> None:
        print("Stopped -> stop(): Ya está detenido.")


class Playing(State):
    def play(self, context: "Player") -> None:
        print("Playing -> play(): Ya está reproduciendo.")

    def pause(self, context: "Player") -> None:
        print("Playing -> pause(): Pausando reproducción...")
        context.change_state(Paused())
        context.pause_playback()

    def stop(self, context: "Player") -> None:
        print("Playing -> stop(): Deteniendo reproducción...")
        context.change_state(Stopped())
        context.stop_playback()


class Paused(State):
    def play(self, context: "Player") -> None:
        print("Paused -> play(): Reanudando reproducción...")
        context.change_state(Playing())
        context.resume_playback()

    def pause(self, context: "Player") -> None:
        print("Paused -> pause(): Ya está en pausa.")

    def stop(self, context: "Player") -> None:
        print("Paused -> stop(): Deteniendo desde pausa...")
        context.change_state(Stopped())
        context.stop_playback()


class Player:
    """Contexto: mantiene una referencia al estado actual y delega las acciones."""
    def __init__(self) -> None:
        self._state: State = Stopped()  # estado por defecto
        print(f"Player inicializado en estado: {self._state.__class__.__name__}")

    def change_state(self, new_state: State) -> None:
        print(f"Cambiando estado: {self._state.__class__.__name__} -> {new_state.__class__.__name__}")
        self._state = new_state

    # Métodos que simulan operaciones reales del reproductor
    def start_playback(self) -> None:
        print(">> Playback iniciado.")

    def pause_playback(self) -> None:
        print(">> Playback pausado.")

    def resume_playback(self) -> None:
        print(">> Playback reanudado.")

    def stop_playback(self) -> None:
        print(">> Playback detenido.")

    # Operaciones públicas que delegan en el estado actual
    def play(self) -> None:
        self._state.play(self)

    def pause(self) -> None:
        self._state.pause(self)

    def stop(self) -> None:
        self._state.stop(self)


if __name__ == "__main__":
    p = Player()
    print()

    p.play()   # desde Stopped -> Playing
    print()
    p.play()   # desde Playing (no hace nada nuevo)
    print()
    p.pause()  # Playing -> Paused
    print()
    p.pause()  # Paused (ya en pausa)
    print()
    p.play()   # Paused -> Playing (resume)
    print()
    p.stop()   # Playing -> Stopped
    print()
    p.stop()   # Stopped (ya detenido)

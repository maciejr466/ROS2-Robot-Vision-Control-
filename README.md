# Sterowanie robotem TurtleBot3 przez klikanie

Projekt pozwala sterować robotem TurtleBot3 w symulatorze Gazebo za pomocą kliknięć w oknie z obrazem. Wykorzystuje ROS 2 Jazzy i działa w Dockerze.

Autorzy: Maciej Rymer, Łukasz Śmichurski

## Wymagania

- Linux z pulpitem (testowane na Ubuntu 24.04)
- Docker i `xhost`
- internet przy budowaniu obrazu i przy starcie symulatora

## Uruchomienie

```bash
git clone https://github.com/maciejr466/ROS2-Robot-Vision-Control-.git
cd ROS2-Robot-Vision-Control-
./run.sh
```

Pierwsze uruchomienie trwa dłużej, bo Docker pobiera ROS 2 i symulator.
Program zatrzymuje się przez `Ctrl+C`.

## Obsługa

- klik nad środkiem okna: robot jedzie w przód
- klik pod środkiem okna: robot jedzie w tył

## Jak to działa

    cam2image --/image_raw--> vision_node --/point--> control_node --/cmd_vel--> TurtleBot3

- `cam2image`: wysyła obraz testowy zamiast kamery
- `vision_node`: pokazuje obraz w oknie i po kliknięciu wysyła położenie punktu na `/point`
- `control_node`: odbiera punkt, porównuje jego `y` ze środkiem obrazu i wysyła prędkość na `/cmd_vel`

Wszystko uruchamia plik `launch/robot.launch.py`.

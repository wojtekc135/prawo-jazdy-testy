# Prawotest — wersja lokalna

## Uruchomienie (Windows)
1. Zainstaluj Python 3.10+.
2. Kliknij dwukrotnie `START_WINDOWS.bat`.
3. Otwórz `http://localhost:8000` w przeglądarce.

## macOS / Linux
W terminalu w folderze projektu: `sh START_MAC_LINUX.sh`, a następnie otwórz `http://localhost:8000`.

## Dane i multimedia
- `data/questions.json` zawiera 3 518 pytań z prawidłową odpowiedzią wyeksportowanych z arkusza `katalog`.
- `data/katalog_zrodlowy.xlsx` to kopia przekazanego skoroszytu.
- `data/topics.json` zawiera 30 nazw tematów i podane liczby referencyjne.
- Wypakuj multimedia do folderu `media` (mogą być w podfolderach). Aplikacja szuka pliku po nazwie.
- Nie zmieniaj nazw plików multimedialnych.
- Plik Excel można ponownie zaimportować z zakładki „Dane” w aplikacji.

## Ważne ograniczenia obecnej wersji
- To lokalny prototyp działający na jednym komputerze; postępy są przechowywane w pamięci przeglądarki (localStorage).
- W arkuszu `katalog` nie ma osobnej kolumny wskazującej jeden z 30 tematów. Dlatego pytania są na razie dostępne w puli podstawowej/specjalistycznej, a widok 30 tematów pokazuje liczby referencyjne. Nie przypisujemy pytań automatycznie do tematów, żeby nie wprowadzać błędnych kategorii.
- Arkusz „W trakcie weryfikacji” nie jest automatycznie dodawany do puli.
- Pliki WMV mogą nie odtwarzać się w każdej przeglądarce. Jeżeli przeglądarka nie obsługuje formatu, trzeba będzie przekonwertować je do MP4.
- Logowanie Google i synchronizacja między urządzeniami nie są jeszcze podłączone.

## Struktura
`server.py` — lokalny serwer i import Excela
`static/` — interfejs
`data/` — pytania i tematy
`media/` — tutaj wypakuj multimedia

# Rabbit ERP – Event Workflow

## Cel

Dokument opisuje pełny proces realizacji zlecenia przez Rabbit Stage Crew – od pierwszego kontaktu z klientem aż do wystawienia faktury i zamknięcia projektu.

---

# ETAP 1 – Zapytanie od klienta

Źródło:

- Telefon
- E-mail
- Polecenie
- Formularz WWW (w przyszłości)

Zbierane informacje:

- Nazwa klienta
- Osoba kontaktowa
- Telefon
- E-mail
- Lokalizacja
- Data
- Godziny pracy
- Rodzaj wydarzenia

Status:

NEW_INQUIRY

---

# ETAP 2 – Analiza zapotrzebowania

Ustalenie:

- liczby osób
- rodzaju pracowników
- liczby Crew Chiefów
- specjalnych kwalifikacji
- przewidywanych nadgodzin

Status:

REQUIREMENTS_DEFINED

---

# ETAP 3 – Warunki realizacji

Ustalenie:

- stawki
- stawki za nadgodziny
- transportu
- hotelu
- parkingu
- posiłków
- wody
- odzieży ochronnej
- innych wymagań

Status:

CONDITIONS_ACCEPTED

---

# ETAP 4 – Utworzenie Eventu

Tworzymy rekord Event.

System nadaje numer.

Przykład:

RSC-2026-0001

Status:

EVENT_CREATED

---

# ETAP 5 – Dobór ekipy

System pokazuje dostępnych pracowników.

Dobieramy:

- Crew Chief
- Stagehands
- Technicians
- Riggers
- Forklift Operators
- Drivers

Status:

CREW_ASSIGNED

---

# ETAP 6 – Potwierdzenia

Każdy pracownik otrzymuje propozycję pracy.

Możliwe odpowiedzi:

- Potwierdzam
- Odrzucam
- Brak odpowiedzi

Status:

CREW_CONFIRMED

---

# ETAP 7 – Realizacja

Crew Chief prowadzi realizację.

Rejestrowane są:

- rzeczywisty start
- rzeczywisty koniec
- nadgodziny
- uwagi

Status:

IN_PROGRESS

Po zakończeniu:

COMPLETED

---

# ETAP 8 – Timesheet

Tworzona jest karta pracy.

Zawiera:

- plan godzin
- rzeczywiste godziny
- nadgodziny
- podpis Crew Chiefa

Status:

TIMESHEET_APPROVED

---

# ETAP 9 – Rozliczenie

System wylicza:

- koszt pracowników
- koszt transportu
- koszt hoteli
- nadgodziny

Status:

READY_FOR_INVOICE

---

# ETAP 10 – Faktura

Generowana jest faktura.

Po opłaceniu:

Status:

CLOSED

---

# Dokumenty powiązane

- DOMAIN_MODEL.md
- EVENT_MODULE.md
- CRM_MODULE.md (powstanie)
- WORKERS_MODULE.md (powstanie)

---

# Cel końcowy

Po zakończeniu wszystkich etapów Event posiada:

✓ Klienta

✓ Osoby kontaktowe

✓ Warunki realizacji

✓ Obsadę

✓ Timesheet

✓ Raport

✓ Fakturę

✓ Historię zmian

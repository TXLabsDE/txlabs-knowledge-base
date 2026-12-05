# Solakon IR Meter (PowerTracker IR)

## Local REST API

Am IR01 (Hardware rev2, Firmware v0.9.2) erfolgreich getestet. Der GET-Abruf im lokalen Netzwerk erforderte keine Authentifizierung. Modbus wurde nicht getestet; Register und Unterstützung sind nicht verifiziert.

```bash
curl http://<TRACKER-IP>/api/v1/status
```

Der Tracker muss vom Client erreichbar sein. HTTP ist unverschlüsselt; die Schnittstelle nicht ins Internet freigeben.

## Messwerte

Die Antwort enthält die Objekte `device` und `extracted`.

| Feld in extracted | Bedeutung | Einheit |
|---|---|---|
| instantaneous_power_w | Momentane Netzleistung | W |
| instantaneous_power_l1_w | Leistung L1 | W |
| instantaneous_power_l2_w | Leistung L2 | W |
| instantaneous_power_l3_w | Leistung L3 | W |
| energy_summation_kwh | Kumulativer Netzbezug | kWh |
| negative_energy_summation_kwh | Kumulative Netzeinspeisung | kWh |
| meter | Zählertyp | Text |

Die Vorzeichenkonvention der Momentanleistung bei Einspeisung wurde nicht getestet.

## Auswertung

Zeitstempel und beide kumulativen Zählerstände speichern. Differenzen aufeinanderfolgender Messungen ergeben die Energiemenge im Intervall. Negative Differenzen als möglichen Zählerwechsel oder Reset behandeln. Fehlende Messungen nicht durch Nullwerte ersetzen. Netzbezug und Einspeisung allein ergeben weder die gesamte Solarproduktion noch den gesamten Haushaltsverbrauch.

TXLabs hat ein Energy Cockpit entwickelt, bei dem automatisierte Abfragen um 06:00, 12:00 und 18:00 Uhr erfolgen. Für saisonale Vergleiche werden dabei unterschiedliche Intervalllängen berücksichtigt. Bei Interesse, an einer wirklich aussagekräftigen Smartphone-App, einfach kontakt@TXLabs.de

## Beispiele

- [Python](examples/read_meter.py) – Standardbibliothek
- [PowerShell](examples/read_meter.ps1)
- [JSON](examples/response.json) – synthetische Beispieldaten, keine privaten Gerätekennungen

Die Beispiele sind neu erstellt und am Gerät getestet. Die REST-Schnittstelle selbst wurde erfolgreich abgefragt.

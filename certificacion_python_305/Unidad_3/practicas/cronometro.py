from datetime import datetime, timedelta
ahora = datetime.now()
hora_programada = ahora.replace(
    hour=22,
    minute=0,
    second=0,
    microsecond=0
)
if hora_programada <= ahora:
    hora_programada += timedelta(days=1)
segundos = int((hora_programada - ahora).total_seconds())
print("Segundos restantes:", segundos)
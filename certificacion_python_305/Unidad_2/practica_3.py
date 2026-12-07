def crear_perfil(nombre, **datos):
    return {"numero_control": "2231", "nombre": nombre, **datos}
perfil = crear_perfil("Santa maria", semestre="3 semestre", carrera="tecnico en programacion")
print(perfil["numero_control"], perfil["nombre"], perfil["semestre"], perfil["carrera"],)
perfil = crear_perfil("Giovanni", semestre="3 semestre", carrera="ingenieria")
print(perfil["numero_control"], perfil["nombre"], perfil["semestre"], perfil["carrera"],)


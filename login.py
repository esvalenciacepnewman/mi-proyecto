def login(user, password):
    if user=="admin" and password == "1234":
        return "Acceso concedido"
    else:
        return "Acceso denegado"

import pytest;


def test_agregar_tarea():
    tarea.agregar("Comprar leche");
    assert "Comprar leche" in tarea.obtener_pendientes();

def test_completar_tarea():
    tarea.agregar("Estudiar");
    tarea.completar("Estudiar");
    assert "Estudiar" not in tarea.obtener_pendientes();

def test_eliminar_tarea():
    tarea.agregar("Lavar la ropa");
    tarea.eliminar("Lavar la ropa");
    assert "Lavar la ropa" not in tarea.obtener_pendientes();

def test_eliminar_tarea_inexistente():
    with pytest.raises(ValueError):
        tarea.eliminar("Hacer ejercicio");

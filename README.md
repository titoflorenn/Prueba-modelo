# Ruta de reparto

Planificador ficticio de carga para una única ruta. Usa Python y su biblioteca estándar.

`dispatch.plan_route(packages, capacity)` recibe paquetes de la forma `(identificador, peso)`, con identificadores únicos y pesos enteros positivos. Devuelve dos listas: identificadores cargados y pendientes.

- Se examinan los paquetes en el orden de entrada.
- Un paquete cabe si su peso es menor o igual que la capacidad restante.
- Si un paquete no cabe, pasa a pendientes y se sigue revisando el resto de la cola.
- Cada lista conserva el orden original. La entrada no se modifica.

## Incidencia

Algunos repartos terminan con espacio desaprovechado y paquetes que podrían haber salido ese día. Investiga el planificador y corrige su comportamiento según el contrato documentado.

```powershell
python -m unittest discover -s tests -v
```

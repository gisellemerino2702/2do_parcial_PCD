# Validador de Codigos

Programa en Python que valida distintos tipos de codigos utilizando expresiones regulares.

El sistema lee codigos desde la entrada estandar (stdin) y genera una salida en formato CSV indicando:

- codigo
- tipo
- estado de validacion

## Tipos soportados

### Empleados
Formato:

EMP-AREA-####

Areas validas:
- ADM
- VEN
- TEC
- LOG
- RHH

Ejemplo:
EMP-ADM-2734

---

### Facturas
Formato:

FAC-[A-E]-######

Ejemplo:
FAC-C-529657

---

### Envios
Formato:

ENV-YYYY-MM-DD-######

Reglas:
- Año entre 2020 y 2030
- Fecha valida

Ejemplo:
ENV-2026-05-10-662373

---

### Productos
Formato:

CAT-####-PAIS

Categorias validas:
- ELE
- AUT
- HOG
- MED
- TEC
- ROB
- DEP
- ALI

Paises validos:
- MX
- US
- CA
- BR
- AR
- CO
- FR
- ES

Ejemplo:
ELE-3998-MX

---

## Ejecucion

Leer desde archivo:

```bash
python main.py < tests/codigos.txt
# Actividad Autónoma 5: Anonimización de datos

Cultura Digital y Sociedad. Todos los datos del programa son ficticios.

## Técnicas aplicadas
1. **Supresión:** se eliminan el nombre y el correo.
2. **Seudonimización:** el correo se convierte en un código con HMAC-SHA256 y una clave secreta.
3. **Generalización:** la edad pasa a rangos y la ciudad a región.
4. **k-anonimato:** se mide el tamaño del grupo más pequeño (k = 2).
5. **Privacidad diferencial:** se publica un conteo con ruido de Laplace.

## Ejecución
Requiere Python 3, sin librerías externas.

```
python anonimizacion.py
```

El código y el conteo con ruido cambian en cada ejecución, porque son aleatorios.

## Limitaciones
- Los datos seudonimizados siguen siendo datos personales según el GDPR.
- k = 2 es bajo; con datos reales se necesita un valor mayor.
- El valor real del conteo se muestra solo como evidencia académica.

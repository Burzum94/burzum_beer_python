# burzum_beer_python
Desarrollo de software con orientación a objetos para pruebas de funcionamiento lógico de Burzum Beer.


Al correr el archivo prueba_integración.py está ejecutando en la terminal lo siguiente: 

PS C:\Users\Usuario\Desktop\Burzum_Beer_Python> python prueba_integracion.py
Datos iniciales cargados con exito.
 - Productos en bodega: 5
 - Mesas disponibles: 4

 - Mesas libres: 4


 Llegada de clientes a la Mesa #1
Estado Mesa #1: <Mesa #1 (4 personas) - Estado: Ocupada - Total: $0.00>


 Stock inicial de Spitfire: 50000.0 ml
Stock de Spitfire después del pedido: 49000.0 ml
Estado actualizado Mesa #1: <Mesa #1 (4 personas) - Estado: Ocupada - Total: $48.00>

Stock de Alitas del Comando (8 piezas) después del pedido: 19.0 unidades

 Probando protección contra errores (Fuerza Bruta)
Error esperado al intentar pedir en una mesa libre: La mesa con ID 2 no está ocupada. No se puede agregar un pedido.
Error esperado al intentar pedir más cantidad de producto que el stock disponible: No hay suficiente stock para la cantidad solicitada.

Cierre de cuenta y liberación de la Mesa #1
Total a pagar por la Mesa #1: $48.00
Estado final Mesa #1: <Mesa #1 (4 personas) - Estado: Libre - Total: $0.00>


 Prueba de integración finalizada con éxito.

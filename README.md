El proyecto presenta un sistema de figuras geométricas diseñado para mostrar cómo funciona la programación orientada a objetos aplicando herencia, 
encapsulamiento y polimorfismo. La idea central es construir una clase base que defina la estructura común de cualquier figura y, a partir de ella, 
crear subclases que representen figuras específicas con comportamientos adaptados a sus características particulares. 
Este enfoque permite reutilizar código, mantener ordenada la lógica del programa y garantizar que cada figura implemente sus propios cálculos de área y perímetro según su naturaleza geométrica.

La clase Figura_geometrica funciona como el punto de partida para todas las demás figuras. Establece dos atributos fundamentales, el ancho y el alto, 
los cuales se manejan mediante propiedades que validan que los valores siempre sean mayores a cero. Este diseño protege los datos y garantiza que las figuras 
creadas sean válidas. La clase incluye un método general para calcular el área, definido como la multiplicación entre ancho y alto, pero deja el método correspondiente 
al perímetro sin implementación para obligar a que cada subclase lo desarrolle según su forma. Además, incorpora un método para representar en texto las dimensiones de 
la figura.

La clase Cuadrado hereda toda la estructura básica, pero adapta el comportamiento a su naturaleza geométrica. Como todos sus lados son iguales, su constructor recibe 
un único valor que se utiliza tanto como ancho como alto. Redefine el cálculo del área utilizando ese mismo lado y proporciona su propia versión del método de perímetro, 
que corresponde a cuatro veces el valor del lado. También personaliza la representación en texto para mostrar únicamente ese lado, ya que no requiere dos dimensiones distintas.

La clase Rectangulo extiende la clase base de una forma más directa porque sí necesita manejar ancho y alto como valores independientes. Su constructor recibe ambos parámetros 
y los pasa al constructor de la clase padre. Ajusta el método del área para reflejar su fórmula específica y define el perímetro como la suma del doble del ancho y del doble del 
alto. Su representación textual indica de manera clara que se trata de un rectángulo y muestra sus dimensiones por separado.

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/362f40f0-1054-47a7-aa7e-5dab44a340a7" />



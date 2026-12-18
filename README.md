1. Búsquedas

• Lineal: revisás uno por uno desde el inicio hasta encontrar el dato. No hace falta que esté ordenado. Tardás O(n) en el peor caso (y O(1) si está primero).

• Binaria: solo sirve si está ordenado. Mirás el medio, descartás la mitad y repetís. Tardás O(\log n) en el peor caso.

2. Ordenamientos y complejidad

• Burbuja (Bubble Sort): compara de a pares vecinos y los cambia si están al revés. En cada pasada el más grande queda al final. Peor/promedio: O(n^2); mejor (ya ordenado, con corte): O(n).

• Inserción (Insertion Sort): agarra un elemento y lo acomoda en su lugar dentro de lo que ya quedó ordenado a la izquierda. Peor/promedio: O(n^2); mejor: O(n).

• Selección (Selection Sort): busca el menor de lo que falta y lo pone en la posición actual. Siempre O(n^2) en tiempo, aunque hace pocos intercambios.

3. Prueba de Burbuja con [1, 7, 3, 2, 0, 8]

• Pasada 1: [1, 3, 2, 0, 7, 8]

• Pasada 2: [1, 2, 0, 3, 7, 8]

• Pasada 3: [1, 0, 2, 3, 7, 8]

• Pasada 4: [0, 1, 2, 3, 7, 8]

• Pasada 5: no hay cambios, listo.

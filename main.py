// EJERCICIO 1 
using System;

class Program1
{
    static void Main()
    {
        string[] nombresEstudiantes = new string[10];
        double[] notasEstudiantes = new double[10];
        int cantidadEstudiantes = 0;
        string opcionMenu = "";

        while (opcionMenu != "0")
        {
            Console.WriteLine("1-Registrar | 2-Mostrar | 3-Promedios | 4-Buscar | 5-Sobre promedio | 6-Mayor/Menor | 0-Salir");
            opcionMenu = Console.ReadLine();

            if (opcionMenu == "1" && cantidadEstudiantes < 10)
            {
                Console.Write("Nombre: ");
                nombresEstudiantes[cantidadEstudiantes] = Console.ReadLine();
                Console.Write("Nota: ");
                notasEstudiantes[cantidadEstudiantes] = double.Parse(Console.ReadLine());
                cantidadEstudiantes++;
            }
            else if (opcionMenu == "2")
            {
                if (cantidadEstudiantes == 0) Console.WriteLine("No hay estudiantes.");
                for (int indice = 0; indice < cantidadEstudiantes; indice++)
                    Console.WriteLine($"{nombresEstudiantes[indice]}: {notasEstudiantes[indice]}");
            }
            else if (opcionMenu == "3")
            {
                for (int indice = 0; indice < cantidadEstudiantes; indice++)
                    Console.WriteLine($"{nombresEstudiantes[indice]} -> Promedio: {notasEstudiantes[indice]}");
            }
            else if (opcionMenu == "4")
            {
                Console.Write("Nombre a buscar: ");
                string nombreBuscado = Console.ReadLine().ToLower();
                bool encontrado = false;
                for (int indice = 0; indice < cantidadEstudiantes; indice++)
                {
                    if (nombresEstudiantes[indice].ToLower() == nombreBuscado)
                    {
                        Console.WriteLine($"{nombresEstudiantes[indice]}: {notasEstudiantes[indice]}");
                        encontrado = true;
                    }
                }
                if (!encontrado) Console.WriteLine("No encontrado.");
            }
            else if (opcionMenu == "5" && cantidadEstudiantes > 0)
            {
                double sumaNotas = 0;
                for (int indice = 0; indice < cantidadEstudiantes; indice++) sumaNotas += notasEstudiantes[indice];
                double promedioCurso = sumaNotas / cantidadEstudiantes;

                for (int indice = 0; indice < cantidadEstudiantes; indice++)
                    if (notasEstudiantes[indice] > promedioCurso) Console.WriteLine(nombresEstudiantes[indice]);
            }
            else if (opcionMenu == "6" && cantidadEstudiantes > 0)
            {
                double mejorNota = notasEstudiantes[0], peorNota = notasEstudiantes[0];
                string mejorNombre = nombresEstudiantes[0], peorNombre = nombresEstudiantes[0];

                for (int indice = 1; indice < cantidadEstudiantes; indice++)
                {
                    if (notasEstudiantes[indice] > mejorNota) { mejorNota = notasEstudiantes[indice]; mejorNombre = nombresEstudiantes[indice]; }
                    if (notasEstudiantes[indice] < peorNota) { peorNota = notasEstudiantes[indice]; peorNombre = nombresEstudiantes[indice]; }
                }
                Console.WriteLine($"Mejor: {mejorNombre} ({mejorNota}) | Peor: {peorNombre} ({peorNota})");
            }
        }
    }
}



// EJERCICIO 2 

using System;

class Program2
{
    static void Main()
    {
        int[] numerosOrdenados = { 2, 5, 8, 12, 16, 23, 30, 42, 55, 70 };
        Console.Write("Numero a buscar: ");
        int numeroBuscado = int.Parse(Console.ReadLine());

        int posicionEncontrada = busquedaB(numerosOrdenados, numeroBuscado);
        Console.WriteLine(posicionEncontrada != -1 ? $"Posicion: {posicionEncontrada}" : "No se encontro.");
    }

    static int busquedaB(int[] arregloNumeros, int numeroBuscado)
    {
        int izquierda = 0, derecha = arregloNumeros.Length - 1;
        while (izquierda <= derecha)
        {
            int medio = (izquierda + derecha) / 2;
            if (arregloNumeros[medio] == numeroBuscado) return medio;
            if (arregloNumeros[medio] < numeroBuscado) izquierda = medio + 1;
            else derecha = medio - 1;
        }
        return -1;
    }
}


// EJERCICIO 3

using System;

class Program3
{
    static void Main()
    {
        int[,] matrizNumeros = {
{ 4, 15, 3, 9 },
{ 12, 7, 25, 1 },
{ 6, 18, 11, 20 }
};

        Console.WriteLine($"Suma total: {SumarMatriz(matrizNumeros)}");
        Console.WriteLine($"Columna del maximo: {ColumnaMaximo(matrizNumeros)}");
    }

    static int SumarMatriz(int[,] matrizNumeros)
    {
        int sumaTotal = 0;
        for (int fila = 0; fila < matrizNumeros.GetLength(0); fila++)
            for (int columna = 0; columna < matrizNumeros.GetLength(1); columna++)
                sumaTotal += matrizNumeros[fila, columna];
        return sumaTotal;
    }

    static int ColumnaMaximo(int[,] matrizNumeros)
    {
        int valorMaximo = matrizNumeros[0, 0], columnaMaxima = 0;
        for (int fila = 0; fila < matrizNumeros.GetLength(0); fila++)
            for (int columna = 0; columna < matrizNumeros.GetLength(1); columna++)
                if (matrizNumeros[fila, columna] > valorMaximo)
                {
                    valorMaximo = matrizNumeros[fila, columna];
                    columnaMaxima = columna;
                }
        return columnaMaxima;
    }
}


// EJERCICIO 4

using System;

class Program4
{
    static void Main()
    {
        double[,] habitacionesHotel = new double[5, 10];
        string opcionMenu = "";

        while (opcionMenu != "0")
        {
            Console.WriteLine("\n1-Registrar | 2-Ingresos piso | 3-% Ocupacion | 4-Vacias piso | 5-Piso vacio | 6-Mas cara | 0-Salir");
            opcionMenu = Console.ReadLine();

            if (opcionMenu == "1")
            {
                Console.Write("Piso (0-4): "); int piso = int.Parse(Console.ReadLine());
                Console.Write("Habitacion (0-9): "); int habitacion = int.Parse(Console.ReadLine());
                if (habitacionesHotel[piso, habitacion] == 0)
                {
                    Console.Write("Precio: ");
                    habitacionesHotel[piso, habitacion] = double.Parse(Console.ReadLine());
                }
                else Console.WriteLine("Ocupada.");
            }
            else if (opcionMenu == "2")
            {
                double mayorIngreso = -1; int mejorPiso = 0;
                for (int piso = 0; piso < 5; piso++)
                {
                    double totalPiso = 0;
                    for (int habitacion = 0; habitacion < 10; habitacion++) totalPiso += habitacionesHotel[piso, habitacion];
                    Console.WriteLine($"Piso {piso}: ${totalPiso}");
                    if (totalPiso > mayorIngreso) { mayorIngreso = totalPiso; mejorPiso = piso; }
                }
                Console.WriteLine($"Mayor ingreso: Piso {mejorPiso}");
            }
            else if (opcionMenu == "3")
            {
                int ocupadas = 0;
                for (int piso = 0; piso < 5; piso++)
                    for (int habitacion = 0; habitacion < 10; habitacion++)
                        if (habitacionesHotel[piso, habitacion] > 0) ocupadas++;
                Console.WriteLine($"Ocupacion: {(ocupadas * 100.0) / 50}%");
            }
            else if (opcionMenu == "4")
            {
                Console.Write("Piso (0-4): "); int piso = int.Parse(Console.ReadLine());
                for (int habitacion = 0; habitacion < 10; habitacion++)
                    if (habitacionesHotel[piso, habitacion] == 0) Console.Write($"{habitacion} ");
                Console.WriteLine();
            }
            else if (opcionMenu == "5")
            {
                for (int piso = 0; piso < 5; piso++)
                {
                    bool pisoVacio = true;
                    for (int habitacion = 0; habitacion < 10; habitacion++)
                        if (habitacionesHotel[piso, habitacion] > 0) pisoVacio = false;
                    if (pisoVacio) Console.WriteLine($"Piso {piso} vacio.");
                }
            }
            else if (opcionMenu == "6")
            {
                double precioMaximo = 0; int pisoCaro = -1, habCara = -1;
                for (int piso = 0; piso < 5; piso++)
                    for (int habitacion = 0; habitacion < 10; habitacion++)
                        if (habitacionesHotel[piso, habitacion] > precioMaximo)
                        {
                            precioMaximo = habitacionesHotel[piso, habitacion];
                            pisoCaro = piso; habCara = habitacion;
                        }
                Console.WriteLine(precioMaximo > 0 ? $"Mas cara: Piso {pisoCaro}, Hab {habCara} (${precioMaximo})" : "Sin ocupadas.");
            }
        }
    }
}


// EJERCICIO 5

using System;

class Program5
{
    static void Main()
    {
        int[,] cargaServidores = new int[10, 10];

        for (int fila = 0; fila < 10; fila++)
        {
            for (int columna = 0; columna < 10; columna++)
            {
                int cargaCpu;
                do
                {
                    Console.Write($"CPU [{fila},{columna}] (0-100): ");
                    cargaCpu = int.Parse(Console.ReadLine());
                } while (cargaCpu < 0 || cargaCpu > 100);

                cargaServidores[fila, columna] = cargaCpu;
            }
        }
    }
}

import java.rmi.registry.LocateRegistry;
import java.rmi.registry.Registry;
import java.util.List;
import java.util.Scanner;
 
public class CalculatorClient {
 
    public static void main(String[] args) {
        String host = "localhost";
 
        try {
            Registry registro = LocateRegistry.getRegistry(host, 1099);
            CalculatorService calculadora =
                    (CalculatorService) registro.lookup("CalculatorService");
 
            Scanner scanner = new Scanner(System.in);
            int opcion;
 
            do {
                mostrarMenu();
                opcion = leerEntero(scanner, "Selecciona una opción: ");
 
                try {
                    switch (opcion) {
                        case 1:
                            ejecutarOperacion(scanner, calculadora, "+");
                            break;
                        case 2:
                            ejecutarOperacion(scanner, calculadora, "-");
                            break;
                        case 3:
                            ejecutarOperacion(scanner, calculadora, "*");
                            break;
                        case 4:
                            ejecutarOperacion(scanner, calculadora, "/");
                            break;
                        case 5:
                            ejecutarOperacion(scanner, calculadora, "^");
                            break;
                        case 6:
                            mostrarHistorial(calculadora.obtenerHistorial());
                            break;
                        case 7:
                            calculadora.limpiarHistorial();
                            System.out.println("Historial remoto eliminado.");
                            break;
                        case 8:
                            System.out.println("Cliente finalizado.");
                            break;
                        default:
                            System.out.println("Opción no válida.");
                    }
                } catch (Exception e) {
                    System.out.println("Error al ejecutar la operación remota: " + e.getMessage());
                }
 
            } while (opcion != 8);
 
            scanner.close();
 
        } catch (Exception e) {
            System.out.println("Error en el cliente RMI.");
            e.printStackTrace();
        }
    }
 
    private static void mostrarMenu() {
        System.out.println("\n===== Cliente RMI: Calculadora distribuida =====");
        System.out.println("1. Sumar");
        System.out.println("2. Restar");
        System.out.println("3. Multiplicar");
        System.out.println("4. Dividir");
        System.out.println("5. Potencia");
        System.out.println("6. Ver historial remoto");
        System.out.println("7. Limpiar historial remoto");
        System.out.println("8. Salir");
    }
 
    private static void ejecutarOperacion(
            Scanner scanner,
            CalculatorService calculadora,
            String operador) throws Exception {
 
        double a = leerDouble(scanner, "Ingresa el primer número: ");
        double b = leerDouble(scanner, "Ingresa el segundo número: ");
        double resultado;
 
        switch (operador) {
            case "+":
                resultado = calculadora.sumar(a, b);
                break;
            case "-":
                resultado = calculadora.restar(a, b);
                break;
            case "*":
                resultado = calculadora.multiplicar(a, b);
                break;
            case "/":
                resultado = calculadora.dividir(a, b);
                break;
            case "^":
                resultado = calculadora.potencia(a, b);
                break;
            default:
                throw new IllegalArgumentException("Operador no reconocido.");
        }
 
        System.out.println("Resultado remoto: " + resultado);
    }
 
    private static int leerEntero(Scanner scanner, String mensaje) {
        while (true) {
            try {
                System.out.print(mensaje);
                return Integer.parseInt(scanner.nextLine());
            } catch (NumberFormatException e) {
                System.out.println("Ingresa un número entero válido.");
            }
        }
    }
 
    private static double leerDouble(Scanner scanner, String mensaje) {
        while (true) {
            try {
                System.out.print(mensaje);
                return Double.parseDouble(scanner.nextLine());
            } catch (NumberFormatException e) {
                System.out.println("Ingresa un número válido.");
            }
        }
    }
 
    private static void mostrarHistorial(List<String> historial) {
        if (historial.isEmpty()) {
            System.out.println("El historial remoto está vacío.");
        } else {
            System.out.println("\nHistorial de operaciones remotas:");
            for (String operacion : historial) {
                System.out.println("- " + operacion);
            }
        }
    }
}

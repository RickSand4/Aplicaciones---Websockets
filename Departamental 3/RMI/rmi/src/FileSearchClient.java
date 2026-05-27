import java.rmi.registry.LocateRegistry;
import java.rmi.registry.Registry;
import java.util.List;
import java.util.Scanner;
 
public class FileSearchClient {
 
    public static void main(String[] args) {
        String host = "localhost";
 
        try {
            Registry registro = LocateRegistry.getRegistry(host, 1099);
            FileSearchService servicio = (FileSearchService) registro.lookup("FileSearchService");
 
            Scanner scanner = new Scanner(System.in);
            int opcion;
 
            do {
                System.out.println("\n===== Cliente RMI: Búsqueda de archivos =====");
                System.out.println("Directorio remoto: " + servicio.obtenerDirectorioBase());
                System.out.println("1. Buscar archivo por nombre");
                System.out.println("2. Buscar archivo por extensión");
                System.out.println("3. Salir");
                System.out.print("Selecciona una opción: ");
 
                opcion = leerEntero(scanner);
 
                switch (opcion) {
                    case 1:
                        System.out.print("Ingresa parte del nombre del archivo: ");
                        String patron = scanner.nextLine();
                        List<String> resultadosNombre = servicio.buscarPorNombre(patron);
                        mostrarResultados(resultadosNombre);
                        break;
 
                    case 2:
                        System.out.print("Ingresa la extensión, por ejemplo .txt, .java o pdf: ");
                        String extension = scanner.nextLine();
                        List<String> resultadosExtension = servicio.buscarPorExtension(extension);
                        mostrarResultados(resultadosExtension);
                        break;
 
                    case 3:
                        System.out.println("Cliente finalizado.");
                        break;
 
                    default:
                        System.out.println("Opción no válida.");
                }
 
            } while (opcion != 3);
 
            scanner.close();
 
        } catch (Exception e) {
            System.out.println("Error en el cliente RMI.");
            e.printStackTrace();
        }
    }
 
    private static int leerEntero(Scanner scanner) {
        try {
            return Integer.parseInt(scanner.nextLine());
        } catch (NumberFormatException e) {
            return -1;
        }
    }
 
    private static void mostrarResultados(List<String> resultados) {
        if (resultados.isEmpty()) {
            System.out.println("No se encontraron archivos.");
        } else {
            System.out.println("\nArchivos encontrados:");
            for (String archivo : resultados) {
                System.out.println("- " + archivo);
            }
        }
    }
}

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.rmi.registry.LocateRegistry;
import java.rmi.registry.Registry;
 
public class FileSearchServer {
 
    public static void main(String[] args) {
        try {
            Path directorioBase = Paths.get("archivos").toAbsolutePath();
 
            crearArchivosDePrueba(directorioBase);
 
            FileSearchService servicio = new FileSearchServiceImpl(directorioBase);
 
            Registry registro = LocateRegistry.createRegistry(1099);
            registro.rebind("FileSearchService", servicio);
 
            System.out.println("Servidor RMI activo.");
            System.out.println("Servicio publicado como: FileSearchService");
            System.out.println("Directorio base: " + directorioBase);
            System.out.println("Esperando solicitudes del cliente...");
 
        } catch (Exception e) {
            System.out.println("Error al iniciar el servidor RMI.");
            e.printStackTrace();
        }
    }
 
    private static void crearArchivosDePrueba(Path directorioBase) throws IOException {
        Files.createDirectories(directorioBase);
        Files.createDirectories(directorioBase.resolve("documentos"));
        Files.createDirectories(directorioBase.resolve("imagenes"));
        Files.createDirectories(directorioBase.resolve("codigo"));
 
        crearArchivoSiNoExiste(
                directorioBase.resolve("reporte_redes.txt"),
                "Reporte de redes de computadoras"
        );
 
        crearArchivoSiNoExiste(
                directorioBase.resolve("documentos/manual_rmi.pdf"),
                "Archivo simulado de manual RMI"
        );
 
        crearArchivoSiNoExiste(
                directorioBase.resolve("documentos/practica_java.docx"),
                "Documento de práctica Java"
        );
 
        crearArchivoSiNoExiste(
                directorioBase.resolve("imagenes/diagrama_rmi.png"),
                "Imagen simulada de diagrama RMI"
        );
 
        crearArchivoSiNoExiste(
                directorioBase.resolve("codigo/ClienteRMI.java"),
                "Código fuente cliente RMI"
        );
 
        crearArchivoSiNoExiste(
                directorioBase.resolve("codigo/ServidorRMI.java"),
                "Código fuente servidor RMI"
        );
    }
 
    private static void crearArchivoSiNoExiste(Path ruta, String contenido) throws IOException {
        if (!Files.exists(ruta)) {
            Files.write(ruta, contenido.getBytes(StandardCharsets.UTF_8));
        }
    }
}

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.rmi.RemoteException;
import java.rmi.server.UnicastRemoteObject;
import java.util.ArrayList;
import java.util.List;
import java.util.stream.Stream;
 
public class FileSearchServiceImpl extends UnicastRemoteObject implements FileSearchService {
 
    private final Path directorioBase;
 
    public FileSearchServiceImpl(Path directorioBase) throws RemoteException {
        super();
        this.directorioBase = directorioBase;
    }
 
    @Override
    public String obtenerDirectorioBase() throws RemoteException {
        return directorioBase.toString();
    }
 
    @Override
    public List<String> buscarPorNombre(String patron) throws RemoteException {
        List<String> resultados = new ArrayList<>();
 
        if (patron == null || patron.trim().isEmpty()) {
            return resultados;
        }
 
        String criterio = patron.toLowerCase().trim();
 
        try (Stream<Path> rutas = Files.walk(directorioBase)) {
            rutas.filter(Files::isRegularFile)
                    .filter(ruta -> ruta.getFileName()
                            .toString()
                            .toLowerCase()
                            .contains(criterio))
                    .forEach(ruta -> resultados.add(directorioBase.relativize(ruta).toString()));
        } catch (IOException e) {
            throw new RemoteException("Error al buscar archivos por nombre", e);
        }
 
        return resultados;
    }
 
    @Override
    public List<String> buscarPorExtension(String extension) throws RemoteException {
        List<String> resultados = new ArrayList<>();
 
        if (extension == null || extension.trim().isEmpty()) {
            return resultados;
        }
 
        String criterio = extension.toLowerCase().trim();
 
        if (!criterio.startsWith(".")) {
            criterio = "." + criterio;
        }
 
        final String extensionBuscada = criterio;
 
        try (Stream<Path> rutas = Files.walk(directorioBase)) {
            rutas.filter(Files::isRegularFile)
                    .filter(ruta -> ruta.getFileName()
                            .toString()
                            .toLowerCase()
                            .endsWith(extensionBuscada))
                    .forEach(ruta -> resultados.add(directorioBase.relativize(ruta).toString()));
        } catch (IOException e) {
            throw new RemoteException("Error al buscar archivos por extensión", e);
        }
 
        return resultados;
    }
}

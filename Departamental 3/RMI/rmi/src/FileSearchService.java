import java.rmi.Remote;
import java.rmi.RemoteException;
import java.util.List;
 
public interface FileSearchService extends Remote {
 
    List<String> buscarPorNombre(String patron) throws RemoteException;
 
    List<String> buscarPorExtension(String extension) throws RemoteException;
 
    String obtenerDirectorioBase() throws RemoteException;
}

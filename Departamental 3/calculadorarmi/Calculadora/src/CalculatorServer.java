import java.rmi.RemoteException;
import java.rmi.registry.LocateRegistry;
import java.rmi.registry.Registry;
 
public class CalculatorServer {
 
    public static void main(String[] args) {
        try {
            CalculatorService calculadora = new CalculatorServiceImpl();
 
            Registry registro;
 
            try {
                registro = LocateRegistry.createRegistry(1099);
                System.out.println("RMI Registry creado en el puerto 1099.");
            } catch (RemoteException e) {
                registro = LocateRegistry.getRegistry(1099);
                System.out.println("Ya existía un RMI Registry en el puerto 1099.");
            }
 
            registro.rebind("CalculatorService", calculadora);
 
            System.out.println("Servidor RMI activo.");
            System.out.println("Servicio publicado como: CalculatorService");
            System.out.println("Esperando solicitudes del cliente...");
 
        } catch (Exception e) {
            System.out.println("Error al iniciar el servidor RMI.");
            e.printStackTrace();
        }
    }
}

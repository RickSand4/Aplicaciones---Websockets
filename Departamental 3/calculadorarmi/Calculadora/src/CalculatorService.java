import java.rmi.Remote;
import java.rmi.RemoteException;
import java.util.List;
 
public interface CalculatorService extends Remote {
 
    double sumar(double a, double b) throws RemoteException;
 
    double restar(double a, double b) throws RemoteException;
 
    double multiplicar(double a, double b) throws RemoteException;
 
    double dividir(double a, double b) throws RemoteException;
 
    double potencia(double base, double exponente) throws RemoteException;
 
    List<String> obtenerHistorial() throws RemoteException;
 
    void limpiarHistorial() throws RemoteException;
}

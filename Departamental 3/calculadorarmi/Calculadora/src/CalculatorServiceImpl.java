import java.rmi.RemoteException;
import java.rmi.server.UnicastRemoteObject;
import java.util.ArrayList;
import java.util.List;
 
public class CalculatorServiceImpl extends UnicastRemoteObject implements CalculatorService {
 
    private final List<String> historial;
 
    public CalculatorServiceImpl() throws RemoteException {
        super();
        historial = new ArrayList<>();
    }
 
    @Override
    public synchronized double sumar(double a, double b) throws RemoteException {
        double resultado = a + b;
        registrarOperacion(a + " + " + b + " = " + resultado);
        return resultado;
    }
 
    @Override
    public synchronized double restar(double a, double b) throws RemoteException {
        double resultado = a - b;
        registrarOperacion(a + " - " + b + " = " + resultado);
        return resultado;
    }
 
    @Override
    public synchronized double multiplicar(double a, double b) throws RemoteException {
        double resultado = a * b;
        registrarOperacion(a + " * " + b + " = " + resultado);
        return resultado;
    }
 
    @Override
    public synchronized double dividir(double a, double b) throws RemoteException {
        if (b == 0) {
            throw new RemoteException("No se puede dividir entre cero.");
        }
 
        double resultado = a / b;
        registrarOperacion(a + " / " + b + " = " + resultado);
        return resultado;
    }
 
    @Override
    public synchronized double potencia(double base, double exponente) throws RemoteException {
        double resultado = Math.pow(base, exponente);
        registrarOperacion(base + " ^ " + exponente + " = " + resultado);
        return resultado;
    }
 
    @Override
    public synchronized List<String> obtenerHistorial() throws RemoteException {
        return new ArrayList<>(historial);
    }
 
    @Override
    public synchronized void limpiarHistorial() throws RemoteException {
        historial.clear();
    }
 
    private void registrarOperacion(String operacion) {
        historial.add(operacion);
        System.out.println("Operación realizada: " + operacion);
    }
}

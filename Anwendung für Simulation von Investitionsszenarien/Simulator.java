import java.util.*;

// Führt die Simulation für mehrere Jahre durch
public class Simulator {
    public static Map<String, List<Double>> runSimulation(List<Investment> investments, int years, Double vlue) {
        Map<String, List<Double>> result = new HashMap<>();

        for (Investment inv : investments) {
            List<Double> values = new ArrayList<>();
            // Startwert
            for (int y = 0; y < years; y++) {
                values.add(vlue);
            }
            result.put(inv.getName(), values);
        }
        return result;
    }

    static Map<String, double[]> simulate(double amount, int years, List<Investment> selected, long l) {
        throw new UnsupportedOperationException("Not supported yet.");
    }
}
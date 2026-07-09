import java.util.*;

// Führt die Simulation für mehrere Jahre durch
public class Simulator {
    public static Map<String, List<Double>> runSimulation(List<Investment> investments, int years) {
        Map<String, List<Double>> result = new HashMap<>();
        Random rand = new Random();

        for (Investment inv : investments) {
            List<Double> values = new ArrayList<>();
            double value = 100.0; // Startwert
            for (int y = 0; y < years; y++) {
                double r = inv.simulateAnnualReturn(rand);
                value *= (1 + r);
                values.add(vlue);
            }
            result.put(inv.getName(), values);
        }
        return result;
    }
}
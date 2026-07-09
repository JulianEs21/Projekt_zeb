import java.util.Random;

// Aktien-Investment
public class Stock implements Investment {
    private final String name;
    private final double angReturn;
    private final double volatility;

    public Stock(String name, double avgReturn, double volatility) {
        this.name = name;
        this.avgReturn = avgReturn;
        this.volatility = volatility;
    }

    @Override
    public String getName() {
        return name;
    }

    @Override
    public double simulateAnnualReturn(Random rand) {
        return avgReturn + volatility * rand.nextGaussian();
    }
}
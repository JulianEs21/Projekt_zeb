import java.util.Random;

// Aktien-Investment
public abstract class Stock implements Investment {
    private final String name;
    private final double angReturn = 0;
    private final double volatility;
    private final double avgReturn;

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

    public double getAngReturn() {
        return angReturn;
    }
}
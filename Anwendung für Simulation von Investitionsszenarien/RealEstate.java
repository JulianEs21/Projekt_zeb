import java.util.Random;

// Immobilien-Investment
public abstract class RealEstate implements Investment {
    private final String name;
    private final double avgReturn;
    private final double volatility;

    public RealEstate(String name, double avgReturn, double volatility) {
        this.name = name;
        this.avgReturn = avgReturn;
        this.volatility = volatility;
    }

    @Override
    public String getname() {
        return name;
    }

    @Override
    public double simulateAnnualReturn(Random rand) {
        return avgReturn + volatility * rand.nextGaussian();
    }
}
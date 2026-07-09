import java.util.Random;

// Anleihen-Investment
public class Bond implements Investment {
    private final String name;
    private final double fixedReturn;

    public Bond(String name, double fixedReturn) {
        this.name = name;
        this.fixedReturn = fixedReturn;
    }

    @Override
    public String getName() {
        return name;
    }

    @Override
    public double simulateAnnualReturn(Random rand) {
        return fixedReturn;
    }
}    
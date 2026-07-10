import java.util.Random;

// Anleihen-Investment
public class Bond implements Investment {
    private final String name = null;
    private final double fixedReturn = 0;

    public Bond() {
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

    @Override
    public double simulateYear(Random rand) {
        throw new UnsupportedOperationException("Not supported yet.");
    }
}    
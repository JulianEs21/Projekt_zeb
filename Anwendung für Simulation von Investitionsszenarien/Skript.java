import java.awt.Color;
import java.awt.Dimension;
import java.awt.Graphics;
import java.util.*;
import javax.swing.*;

/**
 * Hauptklasse für die Simulation
 */
public class Skript {

    // Typensichere Map: String -> Investment
    private static final Map<String, Investment> AVAILABLE_INVESTMENTS = new HashMap<>();

    static {
        AVAILABLE_INVESTMENTS.put("aktien", new Stock());
        AVAILABLE_INVESTMENTS.put("anleihen", new Bond());
        AVAILABLE_INVESTMENTS.put("immobilien", new RealEstate());
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        Random rand = new Random();

        System.out.println("=== Investitions-Simulator ===");
        double amount;
        int years;
        List<Investment> selectedInvestments = new ArrayList<>();

        // Argumentmodus
        if (args.length >= 3) {
            try {
                amount = Double.parseDouble(args[0]);
                years = Integer.parseInt(args[1]);
                String[] chosenClasses = args[2].toLowerCase().split(",");
                for (String cls : chosenClasses) {
                    String trimmed = cls.trim();
                    if (AVAILABLE_INVESTMENTS.containsKey(trimmed)) {
                        selectedInvestments.add(AVAILABLE_INVESTMENTS.get(trimmed));
                    } else {
                        System.out.println("Unbekannte Anlageklasse ignoriert: " + trimmed);
                    }
                }
            } catch (NumberFormatException e) {
                System.out.println("Fehler bei Argumenten. Starte interaktiv.");
                amount = readPositiveDouble(scanner, "Anlagebetrag in EUR: ");
                years = readPositiveInt(scanner, "Anlagezeitraum in Jahren: ");
                selectedInvestments = chooseInvestments(scanner);
            }

            if (selectedInvestments.isEmpty()) {
                System.out.println("Keine gültigen Anlageklassen gewählt.");
                return;
            }

            System.out.println("amount = " + amount);
            System.out.println("years = " + years);
            System.out.println("selected =" + selectedInvestments.size());
        } else {
            amount = readPositiveDouble(scanner, "Anlagebetrag in EUR: ");
            years = readPositiveInt(scanner, "Anlagezeitraum in Jahren: ");
            selectedInvestments = chooseInvestments(scanner);
        }

        // Simulation
        final List<Double> jahreswerte = new ArrayList<>();
        double currentValue = amount;

        jahreswerte.add(currentValue);

        for (int i = 0; i < years; i++) {
            double durchschnitt = 0;

            for (Investment inv : selectedInvestments) {
                durchschnitt += inv.simulateYear(rand);
            }

            durchschnitt/= selectedInvestments.size();

            currentValue *= (1 + durchschnitt / 100.0);

            jahreswerte.add(currentValue);
        }
      
        // Konsolenausgabe
        System.out.println("Endwert nach " + years + " Jahren: "
                + String.format("%.2f EUR", currentValue));

        // Grafische Darstellung
        SwingUtilities.invokeLater(() -> {
            JFrame frame = new JFrame("Entwicklungskurve");
            frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
            frame.add(new Entwicklungskurve(jahreswerte));
            frame.pack();
            frame.setLocationRelativeTo(null);
            frame.setVisible(true);
        });
    }

    // Eingabe-Hilfsmethoden
    private static double readPositiveDouble(Scanner sc, String prompt) {
        double val;
        while (true) {
            System.out.print(prompt);
            try {
                val = Double.parseDouble(sc.nextLine());
                if (val > 0) return val;
            } catch (NumberFormatException ignored) {}
            System.out.println("Bitte eine positive Zahl eingeben.");
        }
    }

    private static int readPositiveInt(Scanner sc, String prompt) {
        int val;
        while (true) {
            System.out.print(prompt);
            try {
                val = Integer.parseInt(sc.nextLine());
                if (val > 0) return val;
            } catch (NumberFormatException ignored) {}
            System.out.println("Bitte eine positive ganze Zahl eingeben.");
        }
    }

    private static List<Investment> chooseInvestments(Scanner sc) {
        List<Investment> list = new ArrayList<>();
        System.out.println("Verfügbare Anlageklassen: Aktien, Anleihen, Immobilien");
        System.out.print("Bitte Anlageklassen durch Komma getrennt eingeben: ");
        String[] chosen = sc.nextLine().toLowerCase().split(",");
        for (String cls : chosen) {
            String trimmed = cls.trim();
            if (AVAILABLE_INVESTMENTS.containsKey(trimmed)) {
                list.add(AVAILABLE_INVESTMENTS.get(trimmed));
            } else {
                System.out.println("Unbekannte Anlageklasse ignoriert: " + trimmed);
            }
        }
        return list;
    }
}

/**
 * Panel zur Darstellung der Entwicklungskurve
 */
class Entwicklungskurve extends JPanel {
    private final List<Double> werte;

    public Entwicklungskurve(List<Double> werte) {
        this.werte = werte;
        setPreferredSize(new Dimension(600, 400));
    }

    @Override
    protected void paintComponent(Graphics g) {
        super.paintComponent(g);

        g.setColor(Color.WHITE);
        g.fillRect(0, 0, getWidth(), getHeight());

        g.setColor(Color.BLACK);
        g.drawLine(50, getHeight() - 50, getWidth() - 20, getHeight() - 50); // X-Achse
        g.drawLine(50, 20, 50, getHeight() - 50); // Y-Achse

        g.setColor(Color.BLUE);
        int xStep = (getWidth() - 70) / (werte.size() - 1);
        int maxHeight = getHeight() - 70;
        double maxValue = werte.stream().mapToDouble(v -> v).max().orElse(1);

        for (int i = 0; i < werte.size() - 1; i++) {
            int x1 = 50 + i * xStep;
            int y1 = (int) (getHeight() - 50 - (werte.get(i) / maxValue) * maxHeight);
            int x2 = 50 + (i + 1) * xStep;
            int y2 = (int) (getHeight() - 50 - (werte.get(i + 1) / maxValue) * maxHeight);
            g.drawLine(x1, y1, x2, y2);
        }
    }
}

/**
 * Investment-Interface
 */
interface Investment {
    double simulateYear(Random rand);
}

// Beispielimplementierungen
class Stock implements Investment {
    @Override
    public double simulateYear(Random rand) {
        return rand.nextDouble() * 10 - 2; // -2% bis +8%
    }
}

class Bond implements Investment {
    @Override
    public double simulateYear(Random rand) {
        return 2 + rand.nextDouble(); // 2% bis 3%
    }
}

class RealEstate implements Investment {
    @Override
    public double simulateYear(Random rand) {
        return 1 + rand.nextDouble() * 4; // 1% bis 5%
    }
}
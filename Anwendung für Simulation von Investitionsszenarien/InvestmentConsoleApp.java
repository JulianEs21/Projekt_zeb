import java.text.DecimalFormat;
import java.text.DecimalFormatSymbols;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Scanner;

public class InvestmentConsoleApp {
    public static void main(String[] args) {
        try (Scanner scanner = new Scanner(System.in)) {
            DecimalFormat moneyFormat = new DecimalFormat("#,##0.00 €", DecimalFormatSymbols.getInstance(Locale.GERMANY));
            DecimalFormat percentFormat = new DecimalFormat("#,##0.00 %", DecimalFormatSymbols.getInstance(Locale.GERMANY));
            
            System.out.println("=================================");
            System.out.println("   Investitions-Simulator");
            System.out.println("=================================");
            System.out.print("Startkapital in Euro: ");
            double amount = readDouble(scanner);
            
            System.out.print("Laufzeit in Jahren: ");
            int years = readInt(scanner);
            
            System.out.println("\nVerfügbare Anlageklassen:");
            System.out.println("1) Aktien");
            System.out.println("2) Anleihen");
            System.out.println("3) Immobilien");
            System.out.print("Ihre Auswahl (z. B. 1,3 oder 'alle'): ");
            String choice = scanner.nextLine().trim();
            
            List<Investment> selected = new ArrayList<>();
            if (choice.isEmpty() || choice.equalsIgnoreCase("alle")) {
                selected.add(new Stock());
                selected.add(new Bond());
                selected.add(new RealEstate());
            } else {
                String[] parts = choice.split(",");
                for (String part : parts) {
                    String token = part.trim();
                    if (token.isEmpty()) {
                        continue;
                    }
                    switch (token) {
                        case "1" -> selected.add(new Stock());
                        case "2" -> selected.add(new Bond());
                        case "3" -> selected.add(new RealEstate());
                        default -> System.out.println("Ungültige Eingabe: " + token);
                    }
                }
            }
            
            if (selected.isEmpty()) {
                System.out.println("Bitte wählen Sie mindestens eine Anlageklasse.");
                return;
            }
            
            Map<String, double[]> results = Simulator.simulate(amount, years, selected, 42L);
            
            System.out.println("\nErgebnisübersicht");
            System.out.println("---------------------------------");
            System.out.printf("Startkapital: %s%n", moneyFormat.format(amount));
            System.out.printf("Laufzeit: %d Jahr(e)%n", years);
            System.out.println("Ausgewählte Anlagen: " + describeSelection(selected));
            
            for (Map.Entry<String, double[]> entry : results.entrySet()) {
                String investmentName = entry.getKey();
                double[] values = entry.getValue();
                System.out.println("\n" + investmentName);
                System.out.println("------------------------------------------------");
                for (int year = 1; year < values.length; year++) {
                    double start = values[year - 1];
                    double end = values[year];
                    double changePct = ((end / start) - 1.0) * 100.0;
                    System.out.printf("Jahr %d: %s  | Veränderung %s%n",
                            year,
                            moneyFormat.format(end),
                            percentFormat.format(changePct));
                }
                double finalCapital = values[years];
                double gain = finalCapital - amount;
                System.out.printf("Endstand: %s | Gewinn: %s%n", moneyFormat.format(finalCapital), moneyFormat.format(gain));
            }
            
            System.out.println("\nFazit");
            System.out.println("---------------------------------");
            for (Map.Entry<String, double[]> entry : results.entrySet()) {
                double[] values = entry.getValue();
                double finalCapital = values[years];
                double gain = finalCapital - amount;
                System.out.printf("%s -> %s Gesamtgewinn%n",
                        entry.getKey(),
                        moneyFormat.format(gain));
            }
        }
    }

    private static String describeSelection(List<Investment> selected) {
        List<String> names = new ArrayList<>();
        for (Investment investment : selected) {
            names.add(investment.getName());
        }
        return String.join(", ", names);
    }

    private static double readDouble(Scanner scanner) {
        while (true) {
            String input = scanner.nextLine().trim();
            try {
                return Double.parseDouble(input.replace(',', '.'));
            } catch (NumberFormatException ex) {
                System.out.print("Ungültige Zahl. Bitte erneut eingeben: ");
            }
        }
    }

    private static int readInt(Scanner scanner) {
        while (true) {
            String input = scanner.nextLine().trim();
            try {
                return Integer.parseInt(input);
            } catch (NumberFormatException ex) {
                System.out.print("Ungültige Zahl. Bitte erneut eingeben: ");
            }
        }
    }
}

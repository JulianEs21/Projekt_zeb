import java.awt.BorderLayout;
import java.awt.Component;
import java.awt.Dimension;
import java.awt.Font;
import java.awt.GridBagConstraints;
import java.awt.GridBagLayout;
import java.awt.Insets;
import java.awt.event.ActionEvent;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import javax.swing.BorderFactory;
import javax.swing.Box;
import javax.swing.BoxLayout;
import javax.swing.JButton;
import javax.swing.JCheckBox;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JOptionPane;
import javax.swing.JPanel;
import javax.swing.JScrollPane;
import javax.swing.JTextArea;
import javax.swing.JTextField;
import javax.swing.SwingUtilities;

/**
 * Einfache und verständliche Swing-Oberfläche zur Simulation von Investitionsszenarien.
 */
public class InvestmentApp {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(InvestmentApp::createAndShowGui);
    }

    private static void createAndShowGui() {
        JFrame frame = new JFrame("Investitions-Simulator");
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setMinimumSize(new Dimension(820, 620));
        frame.setLocationRelativeTo(null);

        JPanel mainPanel = new JPanel(new BorderLayout(10, 10));
        mainPanel.setBorder(BorderFactory.createEmptyBorder(12, 12, 12, 12));

        JPanel inputPanel = new JPanel(new GridBagLayout());
        inputPanel.setBorder(BorderFactory.createTitledBorder("Eingabe"));
        GridBagConstraints c = new GridBagConstraints();
        c.insets = new Insets(6, 6, 6, 6);
        c.anchor = GridBagConstraints.WEST;

        JLabel titleLabel = new JLabel("Geben Sie Startkapital und Laufzeit ein, wählen Sie Anlageklassen und starten Sie die Simulation.");
        titleLabel.setFont(titleLabel.getFont().deriveFont(Font.PLAIN, 13f));

        JTextField amountField = new JTextField("10000", 12);
        JTextField yearsField = new JTextField("5", 8);
        JCheckBox cbStock = new JCheckBox("Aktien", true);
        JCheckBox cbBond = new JCheckBox("Anleihen", true);
        JCheckBox cbReal = new JCheckBox("Immobilien");
        JButton btnRun = new JButton("Simulation starten");
        JButton btnReset = new JButton("Zurücksetzen");

        int row = 0;
        c.gridx = 0;
        c.gridy = row;
        c.gridwidth = 3;
        inputPanel.add(titleLabel, c);

        row++;
        c.gridwidth = 1;
        c.gridx = 0;
        c.gridy = row;
        inputPanel.add(new JLabel("Startkapital in EUR:"), c);
        c.gridx = 1;
        inputPanel.add(amountField, c);

        row++;
        c.gridx = 0;
        c.gridy = row;
        inputPanel.add(new JLabel("Laufzeit in Jahren:"), c);
        c.gridx = 1;
        inputPanel.add(yearsField, c);

        row++;
        c.gridx = 0;
        c.gridy = row;
        inputPanel.add(new JLabel("Anlageklassen:"), c);
        c.gridx = 1;
        inputPanel.add(cbStock, c);
        c.gridx = 2;
        inputPanel.add(cbBond, c);

        row++;
        c.gridx = 1;
        c.gridy = row;
        inputPanel.add(cbReal, c);

        row++;
        c.gridx = 0;
        c.gridy = row;
        c.gridwidth = 3;
        JPanel buttonPanel = new JPanel();
        buttonPanel.setLayout(new BoxLayout(buttonPanel, BoxLayout.X_AXIS));
        buttonPanel.add(btnRun);
        buttonPanel.add(Box.createHorizontalStrut(10));
        buttonPanel.add(btnReset);
        inputPanel.add(buttonPanel, c);

        JTextArea outputArea = new JTextArea();
        outputArea.setEditable(false);
        outputArea.setFont(new Font(Font.MONOSPACED, Font.PLAIN, 12));
        outputArea.setText("Die Ergebnisse erscheinen hier nach dem Start der Simulation.\n");
        JScrollPane scroll = new JScrollPane(outputArea);
        scroll.setBorder(BorderFactory.createTitledBorder("Ergebnis"));

        mainPanel.add(inputPanel, BorderLayout.NORTH);
        mainPanel.add(scroll, BorderLayout.CENTER);
        frame.setContentPane(mainPanel);

        btnRun.addActionListener((ActionEvent e) -> {
            try {
                double amount = Double.parseDouble(amountField.getText().replace(',', '.'));
                int years = Integer.parseInt(yearsField.getText());
                List<Investment> selected = new ArrayList<>();
                if (cbStock.isSelected()) selected.add(new Stock());
                if (cbBond.isSelected()) selected.add(new Bond());
                if (cbReal.isSelected()) selected.add(new RealEstate());

                if (selected.isEmpty()) {
                    showAlert(frame, "Bitte mindestens eine Anlageklasse wählen.");
                    return;
                }

                Map<String, double[]> sim = Simulator.simulate(amount, years, selected, 42L);
                StringBuilder sb = new StringBuilder();
                sb.append("Investitions-Simulation\n");
                sb.append("Startkapital: ").append(formatCurrency(amount)).append("\n");
                sb.append("Laufzeit: ").append(years).append(" Jahr(e)\n");
                sb.append("Anlageklassen: ");
                for (int i = 0; i < selected.size(); i++) {
                    if (i > 0) sb.append(", ");
                    sb.append(selected.get(i).getName());
                }
                sb.append("\n\n");

                for (Map.Entry<String, double[]> ent : sim.entrySet()) {
                    sb.append(ent.getKey()).append("\n");
                    double[] vals = ent.getValue();
                    for (int y = 1; y < vals.length; y++) {
                        double start = vals[y - 1];
                        double end = vals[y];
                        double change = ((end / start) - 1.0) * 100.0;
                        sb.append(String.format(Locale.GERMANY,
                                "  Jahr %d: Start %s | Rendite %s | Ende %s\n",
                                y,
                                formatCurrency(start),
                                formatPercent(change),
                                formatCurrency(end)));
                    }
                    sb.append("\n");
                }
                outputArea.setText(sb.toString());
            } catch (NumberFormatException ex) {
                showAlert(frame, "Bitte nur gültige Zahlen eingeben.");
            }
        });

        btnReset.addActionListener((ActionEvent e) -> {
            amountField.setText("10000");
            yearsField.setText("5");
            cbStock.setSelected(true);
            cbBond.setSelected(true);
            cbReal.setSelected(false);
            outputArea.setText("Die Ergebnisse erscheinen hier nach dem Start der Simulation.\n");
        });

        frame.setVisible(true);
    }

    private static String formatCurrency(double value) {
        return String.format(Locale.GERMANY, "%.2f €", value);
    }

    private static String formatPercent(double value) {
        return String.format(Locale.GERMANY, "%.2f %%", value);
    }

    private static void showAlert(Component parent, String text) {
        JOptionPane.showMessageDialog(parent, text, "Hinweis", JOptionPane.INFORMATION_MESSAGE);
    }
}

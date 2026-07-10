#!/usr/bin/env ruby

class Player
  attr_accessor :name, :money

  def initialize(name, money)
    @name = name
    @money = money
  end

  def win(amount)
    @money += amount
  end

  def lose(amount)
    @money -= amount
  end
end

class Casino
  def initialize(player)
    @player = player
  end

  def start
    loop do
      puts "\n===== RUBY CASINO ====="
      puts "Spieler: #{@player.name}"
      puts "Guthaben: #{@player.money} €"
      puts
      puts "1. Spielautomaten"
      puts "2. Roulette"
      puts "3. Kontostand"
      puts "4. Beenden"

      print "\nAuswahl: "
      choice = gets.to_i

      case choice
      when 1
        slot_machine
      when 2
        roulette
      when 3
        puts "\nDu besitzt #{@player.money} €."
      when 4
        puts "\nDanke fürs Spielen!"
        break
      else
        puts "\nUngültige Eingabe."
      end
    end
  end

  private

  def ask_bet
    print "Einsatz: "
    bet = gets.to_i

    if bet <= 0 || bet > @player.money
      puts "Ungültiger Einsatz!"
      return nil
    end

    bet
  end

  def slot_machine
    bet = ask_bet
    return if bet.nil?

    symbols = ["🍒", "⭐", "💎", "7", "🔔"]
    result = Array.new(3) { symbols.sample }

    puts "\n[ #{result.join(' | ')} ]"

    if result.uniq.length == 1
      win = bet * 5
      puts "JACKPOT! +#{win} €"
      @player.win(win)
    elsif result.uniq.length == 2
      win = bet * 2
      puts "Kleiner Gewinn! +#{win} €"
      @player.win(win)
    else
      puts "Leider verloren."
      @player.lose(bet)
    end
  end

  def roulette
    bet = ask_bet
    return if bet.nil?

    print "Auf welche Zahl (0-36) setzt du? "
    number = gets.to_i

    if number < 0 || number > 36
      puts "Ungültige Zahl."
      return
    end

    winning = rand(0..36)
    puts "Die Kugel landet auf #{winning}."

    if number == winning
      win = bet * 35
      puts "Volltreffer! +#{win} €"
      @player.win(win)
    else
      puts "Leider verloren."
      @player.lose(bet)
    end
  end
end

# --- Start des Spiels ---
print "Spielername: "
name = gets.strip
print "Startguthaben (€): "
money = gets.to_i

player = Player.new(name, money)
casino = Casino.new(player)
casino.start
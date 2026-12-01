import java.util.Random;

public class KnapsackPSO {

    static int[] poids = {2, 1, 3, 2, 4};
    static int[] valeurs = {12, 10, 20, 15, 25};
    static int capacite = 7;

    static int NB_PARTICULES = 10;
    static int NB_ITERATIONS = 50;

    static Random rand = new Random();

    static class Particle {
        int[] position;
        int[] pBest;
        int fitness;
        int pBestFitness;

        Particle(int n) {
            position = new int[n];
            pBest = new int[n];

            for (int i = 0; i < n; i++) {
                position[i] = rand.nextInt(2);
                pBest[i] = position[i];
            }

            fitness = evaluate(position);
            pBestFitness = fitness;
        }
    }

    static int evaluate(int[] solution) {
        int totalPoids = 0;
        int totalValeur = 0;

        for (int i = 0; i < solution.length; i++) {
            if (solution[i] == 1) {
                totalPoids += poids[i];
                totalValeur += valeurs[i];
            }
        }

        if (totalPoids > capacite)
            return 0;

        return totalValeur;
    }

    public static void main(String[] args) {

        Particle[] swarm = new Particle[NB_PARTICULES];

        int[] gBest = null;
        int gBestFitness = 0;

       
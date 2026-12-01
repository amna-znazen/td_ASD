import java.util.Random;

public class KnapsackACO {

    static int[] poids = {2, 1, 3, 2, 4};
    static int[] valeurs = {12, 10, 20, 15, 25};

    static int capacite = 7;

    static int NB_FOURMIS = 10;
    static int NB_ITERATIONS = 50;

    static double[] pheromone =
            {1, 1, 1, 1, 1};

    static Random rand = new Random();

    static int fitness(int[] solution) {

        int p = 0;
        int v = 0;

        for (int i = 0; i < solution.length; i++) {

            if (solution[i] == 1) {
                p += poids[i];
                v += valeurs[i];
            }
        }

        if (p > capacite)
            return 0;

        return v;
    }

    public static void main(String[] args) {

        int[] bestSolution = null;
        int bestFitness = 0;

        for (int iteration = 0; iteration < NB_ITERATIONS; iteration++) {

            for (int ant = 0; ant < NB_FOURMIS; ant++) {

                int[] solution = new int[poids.length];
                int poidsActuel = 0;

                for (int i = 0; i < poids.length; i++) {

                    double heuristique =
                            (double) valeurs[i] / poids[i];

                    double proba =
                            pheromone[i] * heuristique;

                    if (rand.nextDouble() <
                            proba / 10.0) {

                        if (poidsActuel + poids[i]
                                <= capacite) {

                            solution[i] = 1;
                            poidsActuel += poids[i];
                        }
                    }
                }

                int fit = fitness(solution);

                if (fit > bestFitness) {
                    bestFitness = fit;
                    bestSolution = solution.clone();
                }

                for (int i = 0; i < poids.length; i++) {
                    if (solution[i] == 1) {
                        pheromone[i] += fit * 0.01;
                    }
                }
            }

            for (int i = 0; i < pheromone.length; i++) {
                pheromone[i] *= 0.9;
            }
        }

        System.out.println("Meilleure solution :");

        for (int x : bestSolution)
            System.out.print(x + " ");

        System.out.println("\nValeur maximale = "
                + bestFitness);
    }
}
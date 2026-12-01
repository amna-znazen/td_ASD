import java.util.Random;

public class TSP_PSO {

    static int[][] distances = {
            {0, 10, 15, 20},
            {10, 0, 35, 25},
            {15, 35, 0, 30},
            {20, 25, 30, 0}
    };

    static Random rand = new Random();

    static int calculDistance(int[] route) {
        int total = 0;

        for (int i = 0; i < route.length - 1; i++) {
            total += distances[route[i]][route[i + 1]];
        }

        total += distances[route[route.length - 1]][route[0]];

        return total;
    }

    static void melanger(int[] route) {
        for (int i = 0; i < route.length; i++) {
            int j = rand.nextInt(route.length);

            int temp = route[i];
            route[i] = route[j];
            route[j] = temp;
        }
    }

    public static void main(String[] args) {

        int nbVilles = 4;
        int[] gBest = null;
        int bestDistance = Integer.MAX_VALUE;

        for (int iter = 0; iter < 100; iter++) {

            int[] solution = {0, 1, 2, 3};

            melanger(solution);

            int distance = calculDistance(solution);

            if (distance < bestDistance) {
                bestDistance = distance;
                gBest = solution.clone();
            }
        }

        System.out.println("Meilleure route :");

        for (int v : gBest)
            System.out.print(v + " ");

        System.out.println("\nDistance = " + bestDistance);
    }
}
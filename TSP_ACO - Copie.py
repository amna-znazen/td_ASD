import java.util.Random;

public class TSP_ACO {

    static int[][] distances = {
            {0, 10, 15, 20},
            {10, 0, 35, 25},
            {15, 35, 0, 30},
            {20, 25, 30, 0}
    };

    static double[][] pheromone = {
            {1,1,1,1},
            {1,1,1,1},
            {1,1,1,1},
            {1,1,1,1}
    };

    static Random rand = new Random();

    static int calculDistance(int[] route) {

        int total = 0;

        for(int i=0;i<route.length-1;i++) {
            total += distances[route[i]][route[i+1]];
        }

        total += distances[route[route.length-1]][route[0]];

        return total;
    }

    public static void main(String[] args) {

        int nbVilles = 4;

        int[] meilleureRoute = null;
        int meilleureDistance = Integer.MAX_VALUE;

        for(int iteration=0; iteration<50; iteration++) {

            for(int fourmi=0; fourmi<10; fourmi++) {

                boolean[] visite = new boolean[nbVilles];
                int[] route = new int[nbVilles];

                route[0] = 0;
                visite[0] = true;

                for(int i=1;i<nbVilles;i++) {

                    int villeCourante = route[i-1];

                    int prochaineVille = -1;
                    double max = -1;

                    for(int j=0;j<nbVilles;j++) {

                        if(!visite[j]) {

                            double desir =
                                    pheromone[villeCourante][j]
                                    * (1.0 /
                                    distances[villeCourante][j]);

                            if(desir > max) {
                                max = desir;
                                prochaineVille = j;
                            }
                        }
                    }

                    route[i] = prochaineVille;
                    visite[prochaineVille] = true;
                }

                int distance = calculDistance(route);

                if(distance < meilleureDistance) {
                    meilleureDistance = distance;
                    meilleureRoute = route.clone();
                }

                for(int i=0;i<nbVilles-1;i++) {
                    pheromone[route[i]][route[i+1]]
                            += 100.0/distance;
                }
            }

            for(int i=0;i<nbVilles;i++) {
                for(int j=0;j<nbVilles;j++) {
                    pheromone[i][j] *= 0.9;
                }
            }
        }

        System.out.println("Meilleure route :");

        for(int v : meilleureRoute)
            System.out.print(v + " ");

        System.out.println("\nDistance = "
                + meilleureDistance);
    }
}
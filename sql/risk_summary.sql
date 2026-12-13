SELECT scenario, COUNT(*) AS simulations, AVG(npv) AS mean_npv, AVG(CASE WHEN npv<0 THEN 1.0 ELSE 0.0 END) AS probability_of_loss FROM monte_carlo GROUP BY scenario;

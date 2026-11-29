package com.awd.job.health;

import com.awd.job.repository.JobRepository;
import org.springframework.boot.actuate.health.Health;
import org.springframework.boot.actuate.health.HealthIndicator;
import org.springframework.stereotype.Component;

/**
 * Composant "job" de /actuator/health :
 * UP si on peut interroger la table des offres (donc si MySQL répond), DOWN sinon.
 */
@Component
public class JobHealthIndicator implements HealthIndicator {

    private final JobRepository jobRepository;

    public JobHealthIndicator(JobRepository jobRepository) {
        this.jobRepository = jobRepository;
    }

    @Override
    public Health health() {
        try {
            long count = jobRepository.count();
            return Health.up().withDetail("jobs", count).build();
        } catch (Exception ex) {
            return Health.down(ex).build();
        }
    }
}

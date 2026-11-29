package com.awd.candidat.health;

import com.awd.candidat.repository.CandidateRepository;
import org.springframework.boot.actuate.health.Health;
import org.springframework.boot.actuate.health.HealthIndicator;
import org.springframework.stereotype.Component;

/**
 * Composant "candidat" de /actuator/health :
 * UP si on peut interroger la table des candidats, DOWN sinon.
 */
@Component
public class CandidatHealthIndicator implements HealthIndicator {

    private final CandidateRepository candidateRepository;

    public CandidatHealthIndicator(CandidateRepository candidateRepository) {
        this.candidateRepository = candidateRepository;
    }

    @Override
    public Health health() {
        try {
            long count = candidateRepository.count();
            return Health.up().withDetail("candidates", count).build();
        } catch (Exception ex) {
            return Health.down(ex).build();
        }
    }
}

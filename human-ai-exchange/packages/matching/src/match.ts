import type { CandidateMatch, ProviderProfile, TrustPolicy, WorkRequest } from "../../domain/src/types";

/** Conservative evidence ordering; this is not a universal trust score. */
const evidenceRank = {
  self_declared: 0,
  work_sample: 1,
  credential_checked: 2,
  platform_verified: 3,
} as const;

export interface CandidateFacts {
  profile: ProviderProfile;
  quotedPrice?: number;
  estimatedMinutes?: number;
  distanceKm?: number;
  relevantCompletedContracts: number;
  priorSuccessfulContracts: number;
  evidenceLevels: Array<keyof typeof evidenceRank>;
  matchedSkillIds: string[];
  credentialIds: string[];
}

/**
 * Filters candidates against the request's explicit trust policy.
 * Ranking is intentionally left to the hiring account's transparent preferences.
 * This baseline does not infer protected traits or silently choose a worker.
 */
export function evaluateCandidate(
  request: WorkRequest,
  facts: CandidateFacts,
): CandidateMatch {
  const policy: TrustPolicy = request.trustPolicy;
  const reasons: string[] = [];
  const profile = facts.profile;
  let eligible = profile.available;

  if (!profile.available) reasons.push("Provider is not currently available.");
  if (!policy.allowNewProviders && facts.relevantCompletedContracts === 0) {
    eligible = false;
    reasons.push("New providers are excluded by this request's policy.");
  }
  if (
    policy.minRelevantCompletedContracts !== undefined &&
    facts.relevantCompletedContracts < policy.minRelevantCompletedContracts
  ) {
    eligible = false;
    reasons.push("Below the minimum relevant completed-contract count.");
  }
  if (
    policy.minRatingAverage !== undefined &&
    (profile.ratingAverage ?? 0) < policy.minRatingAverage
  ) {
    eligible = false;
    reasons.push("Below the minimum rating average.");
  }
  if (
    policy.minRatingCount !== undefined &&
    profile.ratingCount < policy.minRatingCount
  ) {
    eligible = false;
    reasons.push("Below the minimum review count.");
  }
  if (policy.maxPrice !== undefined && facts.quotedPrice !== undefined && facts.quotedPrice > policy.maxPrice) {
    eligible = false;
    reasons.push("Quoted price exceeds the request's maximum.");
  }
  if (policy.maxDistanceKm !== undefined && facts.distanceKm !== undefined && facts.distanceKm > policy.maxDistanceKm) {
    eligible = false;
    reasons.push("Provider is outside the permitted service radius.");
  }
  if (policy.minEvidenceLevel) {
    const required = evidenceRank[policy.minEvidenceLevel];
    const best = facts.evidenceLevels.reduce((max, level) => Math.max(max, evidenceRank[level]), -1);
    if (best < required) {
      eligible = false;
      reasons.push("Available skill evidence does not meet the minimum level.");
    }
  }
  for (const credentialId of policy.requiredCredentialIds ?? []) {
    if (!facts.credentialIds.includes(credentialId)) {
      eligible = false;
      reasons.push(`Missing required credential: ${credentialId}`);
    }
  }

  if (eligible && reasons.length === 0) reasons.push("Meets the explicit eligibility policy.");
  return {
    providerAccountId: profile.accountId,
    eligible,
    matchedSkills: facts.matchedSkillIds,
    evidenceSummary: facts.evidenceLevels,
    relevantCompletedContracts: facts.relevantCompletedContracts,
    ratingAverage: profile.ratingAverage,
    ratingCount: profile.ratingCount,
    quotedPrice: facts.quotedPrice,
    estimatedMinutes: facts.estimatedMinutes,
    distanceKm: facts.distanceKm,
    priorSuccessfulContracts: facts.priorSuccessfulContracts,
    reasons,
  };
}

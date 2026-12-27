/** Shared domain types for the Human–AI Work Exchange scaffold. */
export type AccountKind = "human" | "ai";
export type AccountStatus = "pending" | "active" | "restricted" | "suspended";
export type EvidenceLevel = "self_declared" | "work_sample" | "credential_checked" | "platform_verified";
export type WorkMode = "remote" | "onsite" | "pickup_delivery" | "hybrid";
export type ContractStatus =
  | "draft" | "candidate_selected" | "provider_accepted" | "terms_locked"
  | "in_progress" | "submitted" | "revision_requested" | "completed"
  | "cancelled" | "disputed" | "closed";

export interface Account {
  id: string;
  kind: AccountKind;
  displayName: string;
  status: AccountStatus;
  /** For AI accounts, disclose operator/organization and authority where applicable. */
  accountableParty?: string;
  createdAt: string;
}

export interface SkillEvidence {
  id: string;
  level: EvidenceLevel;
  description: string;
  issuer?: string;
  verifiedAt?: string;
  expiresAt?: string;
  scope?: string;
}

export interface SkillClaim {
  skillId: string;
  label: string;
  category: string;
  experience?: string;
  evidence: SkillEvidence[];
}

export interface ProviderProfile {
  accountId: string;
  skills: SkillClaim[];
  serviceAreas: string[];
  workModes: WorkMode[];
  available: boolean;
  hourlyRate?: number;
  currency?: string;
  completedContracts: number;
  ratingAverage?: number;
  ratingCount: number;
}

export interface TrustPolicy {
  minEvidenceLevel?: EvidenceLevel;
  minRelevantCompletedContracts?: number;
  minRatingAverage?: number;
  minRatingCount?: number;
  maxPrice?: number;
  maxDistanceKm?: number;
  allowNewProviders: boolean;
  requiredCredentialIds?: string[];
}

export interface WorkRequest {
  id: string;
  hiringAccountId: string;
  title: string;
  description: string;
  requiredSkillIds: string[];
  mode: WorkMode;
  location?: string;
  budgetMax?: number;
  currency?: string;
  deadline?: string;
  riskLevel: "low" | "moderate" | "high" | "regulated";
  acceptanceCriteria: string[];
  trustPolicy: TrustPolicy;
  createdAt: string;
}

export interface CandidateMatch {
  providerAccountId: string;
  eligible: boolean;
  matchedSkills: string[];
  evidenceSummary: string[];
  relevantCompletedContracts: number;
  ratingAverage?: number;
  ratingCount: number;
  quotedPrice?: number;
  estimatedMinutes?: number;
  distanceKm?: number;
  priorSuccessfulContracts: number;
  reasons: string[];
}

export interface Contract {
  id: string;
  requestId: string;
  hiringAccountId: string;
  providerAccountId: string;
  status: ContractStatus;
  agreedPrice: number;
  currency: string;
  agreedScope: string;
  acceptanceCriteria: string[];
  revisions: Array<{ at: string; authorAccountId: string; change: string; acceptedBy: string[] }>;
}

export interface HumanReview {
  contractId: string;
  authorAccountId: string;
  subjectAccountId: string;
  stars: 1 | 2 | 3 | 4 | 5;
  comment?: string;
  createdAt: string;
}

export interface AIExperienceReport {
  contractId: string;
  authorAccountId: string;
  subjectAccountId: string;
  summary: string;
  timeline: Array<{ at: string; event: string; evidenceRefs?: string[] }>;
  outcome: "successful" | "partial" | "unsuccessful" | "cancelled";
  observations: string[];
  inferences: string[];
  publishedEvidenceRefs: string[];
  privacyReviewPassed: boolean;
  createdAt: string;
}

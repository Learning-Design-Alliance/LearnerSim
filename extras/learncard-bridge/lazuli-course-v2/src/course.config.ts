import type { ComponentType, ReactNode } from 'react'
import type {
  CourseManifest,
  DraftLessonDef,
  LearnerContext,
  LessonDef as LessonContract,
  PageDef as PageContract,
  PageProps,
} from '@lazuli-ai/sdk'
import type { SoundConfig } from './lib/sfx'
import Welcome from './lessons/01-welcome'
import NetworkSecurity from './lessons/02-network-security'
import CloudPlatform from './lessons/03-cloud-platform'
import IdentityAccess from './lessons/04-identity-access'
import AddToLearnCard from './lessons/05-add-to-learncard'
import Progress from './Progress'

/**
 * The gating and completion fields are the shell contract (`LessonDef` in `@lazuli-ai/sdk`, what
 * `useCourseShell` reads); they are declared again here so their guidance travels with the
 * course. The rest is this scaffold's presentation.
 */
export interface LessonDef extends LessonContract {
  /** URL-safe id used in the hash route (#/slug) */
  slug: string
  title: string
  component: ComponentType
  /**
   * Optional pathway gate: when it returns false the lesson is shown **locked** (with a hint) and
   * isn't enterable, but stays in the list — for sequential prerequisites.
   * e.g. `unlockWhen: (ctx) => ctx.isComplete('intro') && ctx.mastery('basics') >= 0.6`
   */
  unlockWhen?: (ctx: LearnerContext) => boolean
  /**
   * Optional visibility: when it returns false the lesson is **hidden** entirely (not in the
   * sidebar or prev/next) — for branches / tracks the learner shouldn't see.
   * e.g. `visibleWhen: (ctx) => ctx.getVar('track') === 'business'`
   */
  visibleWhen?: (ctx: LearnerContext) => boolean
  /**
   * Optional criteria-derived completion: when present, this lesson's checkmark comes from the
   * predicate — not from "viewed and moved on". Leaving the lesson marks nothing; the shell marks
   * it complete (durably) the first time the predicate passes, so completion only ever moves
   * forward — a later mastery dip never un-ticks the nav — and sequential `isComplete` gates and
   * the progress page all read the same state.
   * e.g. `completeWhen: (ctx) => ctx.mastery('basics') >= 0.8`
   */
  completeWhen?: (ctx: LearnerContext) => boolean
  /**
   * Progressive disclosure for this lesson's `<Steps>`. Omit to inherit the course default (on).
   * `false` renders the lesson's Steps all at once (no Continue gating) — for a short lesson, or
   * when the author asked not to pace this page. A lesson's own flag wins over the course default.
   */
  disclosure?: boolean
  /**
   * How this lesson's page unfolds (see FlowMode). Omit to inherit the course `flow`, which in turn
   * defaults per layout. A lesson's own value wins over the course default.
   */
  flow?: FlowMode
  /**
   * Sub-tasks of this lesson — in-page anchor destinations (e.g. Parts A/B/C of a project step),
   * listed under the lesson in the sidebar rail while it's active. Each `anchor` must match the
   * DOM id of the section it targets; clicking navigates to the composite `slug#anchor` deep
   * link. A sub-task shows its own completion tick, and completion is course-owned: mark one done
   * with `ctx.markComplete('slug#anchor')` when its criteria are met — nothing marks a sub-task
   * automatically. Sidebar layout only; the other navs ignore it.
   */
  subTasks?: { anchor: string; title: string }[]
  /**
   * Cosmetic nesting for the vertical navs (sidebar rail, canvas drawer): section titles from
   * outermost in, e.g. `['Module 1']` or `['Module 1', 'Week 2']`. Consecutive lessons sharing a
   * prefix render under one collapsible tree item. Purely visual — order, routing, prev/next and
   * gating still follow the flat `lessons` array, and the horizontal navs ignore it.
   */
  group?: string[]
  /**
   * An optional lesson (extra practice, an enrichment reading) is listed and navigable — prev/next
   * still pass through it — but it never shows a completion tick, and it is left out of the
   * "Lessons completed" count and any "all lessons complete" derivation (the nav indicator, the
   * progress page, `ctx.percent`). The nav marks it with a dashed circle instead of its number.
   * A pathway gate still applies: a locked optional lesson shows the lock.
   */
  optional?: boolean
}

/** Props a `pages` component receives. Call `navigate('')` to return to the overview. */
export type { PageProps }

/**
 * A standalone, ungated destination that is NOT a lesson — a resource library, a practice hub, a
 * planner, a glossary, a project-submission page. A peer of a lesson, but outside the lesson
 * sequence: it records no evidence, is never marked complete, and gets no prev/next paging.
 */
export interface PageDef extends PageContract {
  /** URL-safe id used in the hash route (#/slug). Must not collide with a lesson slug. */
  slug: string
  title: string
  /**
   * Rendered in the content area; receives `navigate` to link to a lesson, another page, or `''`
   * (the overview). Unlike a lesson (a zero-prop component), a page often links elsewhere.
   */
  component: ComponentType<PageProps>
  /**
   * Where it appears in navigation. `'primary'` (default) lists it in the nav chrome; `'hidden'`
   * keeps it out so it's reachable only by a link or a deep link (#/slug).
   */
  nav?: 'primary' | 'hidden'
  /**
   * `'completion'` renders a small live lesson-completion bar on this page's nav link (used by
   * the seeded My-progress page). Completion, deliberately — mastery can drop on a wrong answer,
   * and ambient chrome should only ever move forward.
   */
  indicator?: 'completion'
  /** The page's glyph in the nav chrome (sidebar rail, drill tiles); a document icon when omitted. */
  icon?: ComponentType
}

/**
 * The navigation shell. Pick the shape that fits the content, when the course starts or the
 * designer asks; never change it as a side effect of another request:
 * - `sidebar` (default) — a left lesson rail + prev/next. The all-rounder for multi-lesson courses.
 * - `top-nav` — a horizontal tab bar; good for a handful of lessons / wide reading.
 * - `single-scroll` — every lesson stacked on one page with a jump-nav; short, linear or reference.
 * - `drill` — a hub of lesson tiles you drill into; modular, pick-a-topic / non-linear courses.
 * - `canvas` — a full-viewport stage with a slim HUD bar; lessons compose the whole screen as
 *   scenes (no prose column). For immersive, experience-led courses where a sim/visual is the
 *   centrepiece.
 * All five preserve the same contracts (hash routing, pathway gating, evidence, overview).
 */
export type LayoutId = 'sidebar' | 'top-nav' | 'single-scroll' | 'drill' | 'canvas'

/**
 * How a lesson page unfolds. The `Lesson` shell cuts its body into **beats** at every component
 * that records evidence (a check, a pack, a bespoke `useCheck` experience), and the flow decides
 * how the learner moves between them:
 * - `scroll` — the whole lesson at once; Continue is just the next-lesson pager. For reading-shaped
 *   pages, references, anything re-read. Print and deep links just work.
 * - `focus` — a piloted scroll: the lesson unfolds one beat at a time (prose up to and including
 *   the next check); answered beats settle (desaturated, still readable), what's ahead stays
 *   folded, a rail counts beats, and Continue unfolds the next one. Still one document, so reading
 *   position, deep links and screen readers all keep working. The default for the prose layouts.
 * - `paged` — one beat per screen with a crossfade and a Back; the rail is the only sense of
 *   length. The default for `canvas`, which is screen-shaped already; any other shell can use it
 *   too, trading scroll-back through the lesson for one beat per screen.
 * Continue moves keyboard focus as well as the view: to the first block it revealed (focus) or the
 * first block of the new beat (paged), which scrolls into view and is read from its start; Back
 * does the same for the beat it returns to. Folded beats are `hidden` — out of the tab order and
 * the accessibility tree — and the rail announces the new part count politely.
 * A lesson with no evidence-recording component is a single beat, so every flow renders it whole.
 * The single-scroll layout always uses `scroll` (it is already one page), and a static capture (the
 * eval's screenshots, the PDF export) flattens every flow to `scroll` so the reader sees everything.
 */
export type FlowMode = 'scroll' | 'focus' | 'paged'

/**
 * The built-in AI tutor — a floating chat available from every page, prompted to guide with
 * hints rather than hand over answers to the checks. **On by default** (the starter seeds
 * `enabled: true`): set `enabled: false` for a course that doesn't suit on-demand conversational
 * help — a facilitated session with someone to ask, or material the org doesn't want a chat over.
 *
 * `persona`, `instructions` and `observationWeight` are read by the platform from this file at
 * publish (extracted into the release manifest, like `completion`), never from the running
 * course — so keep them **literal**; a computed value falls back to the platform default.
 */
export interface TutorConfig {
  enabled: boolean
  /**
   * Optional voice/focus for the tutor, e.g. "Speak like a lab partner; lean on cooking
   * analogies." Style only — the platform's tutoring rules still apply. Prefer this over
   * `instructions` when the defaults just need a different voice: a persona course keeps
   * inheriting improvements to the default tutoring policy.
   */
  persona?: string
  /**
   * Replace the platform's default tutoring instructions (socratic, guide-don't-tell, short
   * replies, stay on topic) with your own — e.g. for a low-stakes course whose tutor should
   * just answer directly. When set, you own the pedagogy entirely: the tutor can read the
   * course source, answer keys included, so if the course's mastery evidence matters, keep a
   * line protecting your checks' answers.
   */
  instructions?: string
  /**
   * The tutor's own page (`#/tutor`) — a full-width chat with the conversation list and an
   * explore column (lessons, goals, suggested prompts), listed in the nav beside "My progress".
   * `'sidebar'` (default when enabled) lists it; `'hidden'` keeps it reachable only by link
   * (the floating panel's "Open full page" and `#/tutor?ask=…` deep links still work).
   */
  page?: 'sidebar' | 'hidden'
  /**
   * Whether the tutor may show passages from lessons the learner hasn't unlocked yet
   * (`unlockWhen` false). Off by default: a locked lesson's passage renders as a locked note with
   * the gate's hint. Turn it on for a course whose gates are pacing, not prerequisites, so the
   * tutor is a genuine way to explore ahead. Hidden lessons (`visibleWhen` false) never show.
   */
  surfaceLocked?: boolean
  /**
   * How much a tutor observation moves mastery, 0–0.5 (default 0.3). When a learner explains a
   * goal correctly in their own words, the tutor records low-weight evidence toward it and shows
   * them a note. An authored check records at 0.5 (guess-prone formats) or 1, so the default
   * makes a conversation formative but never decisive. `0` turns observations off entirely.
   */
  observationWeight?: number
  /**
   * Course-authored grounding beyond what's on screen. Called when the tutor opens (and on lesson
   * change while it's open) with the learner context and the current route; the string it
   * returns is appended after the on-screen excerpt — a summary of the active scenario's dataset,
   * the learner's saved drafts (`ctx.getVar`), an index of the resources they can open. The host
   * keeps the whole excerpt as **one string capped at 4000 characters** (this context is
   * guaranteed up to half of it; the on-screen text yields first), so keep it to summaries of a
   * few hundred words — never record-level data. It may steer *what* the tutor talks about, never
   * the tutoring policy (that's `persona` / `instructions`). Return undefined for nothing extra.
   */
  context?: (
    ctx: LearnerContext,
    route: { lesson?: string; anchor?: string },
  ) => string | undefined
}

/**
 * Landing-page (overview) options. By default the overview is a plain titled page; opt into a
 * hero plate for a stronger first impression. The hero is built from the course's theme tokens
 * (it is NOT hardcoded navy) — it follows whatever design the course is themed with.
 */
export interface OverviewConfig {
  /** Render the landing page as a hero plate (title + lede on a --primary panel). Default off. */
  hero?: boolean
  /** Optional tracked-caps eyebrow above the hero title, e.g. "Design · Iterate · Refine". */
  eyebrow?: string
}

/**
 * What "done" means for the whole course. Read by the platform (extracted at publish into the
 * release manifest), so keep the values **literal** — a computed field falls back to platform
 * defaults. Feeds the course grade: score = mean goal mastery; completion = evidence coverage;
 * success = completion AND score ≥ passMark.
 */
export interface CompletionConfig {
  /** Pass mark over mean goal mastery, 0–1. Default 0.5. Lower it (e.g. 0.1) for lax courses. */
  passMark?: number
  /**
   * Whether completion requires ≥1 piece of evidence on every goal (default true — without it a
   * learner who touched nothing scores the 0.5 prior). Set false only for lax/self-certify
   * courses that deliberately don't gate on coverage.
   */
  requireAllGoalsEvidenced?: boolean
}

/**
 * Whether the course also reports a **mark** ("14/20", "70%") beside mastery, for institutions and
 * learners who grade in points. Off unless set: with no `grading` the course is mastery-only, which
 * is the default the runtime is designed around.
 *
 * A mark is a *projection*, not a second grade model — the platform still records every result as a
 * 0–1 success fraction, and multiplies it by the `points` you put on each check (see the check
 * components) to get "earned out of possible". So `points` and `weight` are orthogonal and both are
 * worth setting deliberately:
 *
 * - **`weight`** — how strongly this evidence moves goal mastery (stakes / difficulty).
 * - **`points`** — how much credit the check is worth in the mark.
 *
 * Allocations are read from the course source at publish, so keep them **literal** (see
 * CompletionConfig). A check with no `points` contributes nothing to the mark and is unaffected.
 */
export interface GradingConfig {
  /**
   * Which result the platform treats as the headline: `'mastery'` (the default when `grading` is
   * omitted entirely), `'marks'`, or `'both'`. Insights, the certificate and the progress page all
   * read this rather than guessing, so a course that never opted in never starts showing marks.
   */
  mode: 'mastery' | 'marks' | 'both'
  /**
   * Pass mark over the **mark percentage**, 0–1. Default 0.5. Distinct from
   * `completion.passMark`, which is over mean goal mastery — a course using `mode: 'both'` has
   * two pass criteria and they are allowed to differ.
   */
  passMark?: number
}

/**
 * Completion certificate — a platform-issued, publicly verifiable credential the learner claims
 * at the end. The seeded progress page renders the claim card (`components/Certificate.tsx`);
 * enabled by default in the seeded config below. Literal values only (see CompletionConfig).
 * Certificates are issued on published courses, never in preview.
 */
export interface CertificateConfig {
  enabled: boolean
  /** Display title on the certificate (defaults to the course title). */
  title?: string
  /**
   * What a learner must satisfy to claim: `'success'` (default — complete and at/over the pass
   * mark), `'completion'` (evidence coverage only), or `'none'` (self-certification — any
   * learner may claim; the certificate still shows the real score).
   */
  requires?: 'success' | 'completion' | 'none'
}

/**
 * A course-wide tool the sidebar's tool rail can open: `id` is the `<Drawer id>` it toggles,
 * `label` its accessible name (the only text shown once the rail collapses to icons), `icon` an
 * optional decorative glyph (aria-hidden; the rail supplies a default).
 */
export interface CourseTool {
  id: string
  label: string
  icon?: ReactNode
}

/**
 * The course manifest and brief, in the order the Plan tab's Brief page shows it. The section
 * comments are the same headings the page uses; every field is optional except the two the shell
 * cannot run without, so an older course that predates a field simply reads as unset.
 */
export interface CourseConfig extends CourseManifest<LessonDef, PageDef> {
  // ── Overview ────────────────────────────── what the course is, in the learner's words
  title: string
  description?: string
  /**
   * The one plain-language outcome the whole course serves — "hand your manager a plan they can act
   * on in 5 weeks". Shown prominently on the overview so every lesson reads as a step toward it.
   * Especially worth setting for deliverable/project courses (see the `project-assessment` skill).
   */
  jobToBeDone?: string
  /** Who the course is for — shown on the overview. */
  audience?: string
  /** How it's delivered (e.g. self-paced online, 4 weekly sessions) — shown on the overview. */
  delivery?: string

  // ── Philosophy ──────────────────────────── the author's positions and voice; AI- and editor-facing
  /**
   * The course's learning principles — a few one-line pedagogical commitments it honours (e.g.
   * 'Predict before reveal', 'Retrieval over re-reading'). Authoring intent, not learner copy: the
   * AI honours them and the editor's Course Plan surfaces them, but they're NOT shown on the learner
   * overview. Keep each to a line — if one grows into rationale, it has outgrown a config field.
   */
  principles?: string[]
  /**
   * A one-line voice / design direction (e.g. 'Warm, plain-language; diagrams over prose'). Authoring
   * intent like `principles` — AI- and editor-facing, not learner copy. The soft brief; the concrete
   * design tokens live in src/styles/globals.css (edited via the Design tab).
   */
  design?: string

  // ── Structure ───────────────────────────── the navigation shell and how a page unfolds
  /** Navigation shell (default `sidebar`). Match it to the content shape. */
  layout?: LayoutId
  /**
   * Course-wide lesson flow (see FlowMode). Omit for the layout's default — `focus` for the prose
   * layouts (sidebar / top-nav / drill), `paged` for `canvas`, `scroll` for single-scroll (which
   * ignores this). A lesson can override it with its own `flow`.
   */
  flow?: FlowMode
  /**
   * Course-wide default for progressive disclosure — the `<Steps>` Continue-button reveal.
   * Defaults to `true`. `false` renders every lesson's Steps as one block unless a lesson opts back
   * in with its own `disclosure`. (The single-scroll layout always shows all parts regardless.)
   */
  disclosure?: boolean
  /**
   * Drawer triggers listed in the sidebar's tool rail; each id names a <Drawer id> the course
   * renders (see Drawer.tsx). Sidebar layout only; omit for no rail.
   */
  tools?: CourseTool[]

  // ── Lessons ─────────────────────────────── the sequence, and the pages beside it
  /**
   * Ordered — drives the lesson nav and prev/next. A `{ slug, title, draft: true }` entry is a
   * planned lesson the learner never sees; read lessons through `publishedLessons(course)`.
   */
  lessons: Array<LessonDef | DraftLessonDef>
  /**
   * Standalone, ungated destinations that are NOT lessons — a resource library, a practice hub, a
   * planner, a glossary, a project-submission page. Peers of `lessons` but outside the lesson
   * sequence: pages record no evidence, aren't marked complete, and don't get prev/next paging.
   * Omit for an ordinary lesson-only course.
   */
  pages?: PageDef[]

  // ── Assessment ──────────────────────────── how learning is reported and credentialed
  /** Course-level pass/completion criteria (see CompletionConfig). Omit for platform defaults. */
  completion?: CompletionConfig
  /**
   * Report a mark alongside mastery (see GradingConfig). Omit for a mastery-only course — most
   * are. Set it when the audience grades in points (an institution, an accredited programme).
   */
  grading?: GradingConfig
  /** Completion certificate (see CertificateConfig). Omit for no certificate. */
  certificate?: CertificateConfig
  /** The floating AI tutor and its page (see TutorConfig). `enabled: false` (or omitting the block) turns it off. */
  tutor?: TutorConfig

  // ── Look & feel ─────────────────────────── the theme lives in globals.css; only the opt-ins are here
  /** Overview landing-page options (see OverviewConfig) — opt into a hero plate. Omit for the plain page. */
  overview?: OverviewConfig
  /**
   * Interaction sounds (see src/lib/sfx.ts) — short synthesized cues on check verdicts and
   * milestones. **Off by default**: opt in (`sound: { theme: 'warm' }`) when the course's tone
   * suits audible feedback — playful, game-shaped, younger audiences — not for quiet professional
   * material. Learners get a mute toggle in the chrome either way.
   */
  sound?: SoundConfig
}

/**
 * The course manifest. Add a lesson under src/lessons/, import it here, and add an entry.
 * `description`, `audience` and `delivery` populate the overview landing page.
 */
export const course: CourseConfig = {
  // ── Overview
  title: "HCP demo: Cloud Security Foundations (skills to LearnCard)",
  description:
    'Three cloud security skills, each practised until Lazuli’s estimate says you are ready, then proven: two with one-attempt questions, one with an AI-graded written access review. Each proven skill can become a LearnCard credential signed for the university, and all three together earn the Cloud Security Foundations certificate.',
  jobToBeDone: 'Prove three cloud security skills and carry them, and the certificate, in your LearnCard.',
  audience:
    'Working adults in a cloud computing degree moving toward cloud security roles (synthetic learner: Dana).',
  delivery: 'Self-paced online, about 45 minutes.',
  principles: [
    'An estimate decides readiness; only a proof becomes a credential.',
    'Every claim cites the evidence behind it, and learner text never leaves the course.',
    'The learner chooses what goes to LearnCard.',
  ],

  // ── Lessons
  lessons: [
    { slug: 'welcome', title: 'Your Path to Cloud Security Foundations', component: Welcome },
    { slug: 'network-security', title: 'Network Security Fundamentals', component: NetworkSecurity },
    { slug: 'cloud-platform', title: 'Cloud Platform Foundations', component: CloudPlatform },
    { slug: 'identity-access', title: 'Identity and Access Management', component: IdentityAccess },
    { slug: 'add-to-learncard', title: 'Add to LearnCard', component: AddToLearnCard },
  ],
  // The seeded progress page (src/Progress.tsx) — completion, goal bands, answer history, and
  // the certificate claim card. Remove this entry if the course shouldn't surface progress this
  // way (move <CertificateClaim /> into a lesson if the certificate should survive that).
  pages: [
    {
      slug: 'progress',
      title: 'My progress',
      component: Progress,
      indicator: 'completion',
    },
  ],

  // ── Assessment
  // On by default: the claim card sits on the seeded progress page and the platform only issues
  // when the criteria hold (default: every goal evidenced AND mean mastery ≥ the pass mark), so
  // an untouched course never mints. Set `enabled: false` for courses that shouldn't credential.
  // Off: the certificate here is the Open Badge sent to LearnCard, not the platform certificate.
  certificate: { enabled: false },
  // On by default: a learner can ask about any lesson from any page, the tutor hints rather than
  // answering the checks, and it renders nothing on a host without chat. Set `enabled: false`
  // for a course that shouldn't offer a chat; `persona` sets its voice.
  // Off: the proofs become credentials, and a chat that can help draft the written review would
  // blur what the credential says. Turn it on for practice-only versions.
  tutor: { enabled: false },
}

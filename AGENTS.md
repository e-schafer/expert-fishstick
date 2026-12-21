# Projet SCAD Renderer : consignes pour les agents et leur coordination

Plusieurs agents collaborent pour produire des modèles OpenSCAD prêts pour la production et imprimables en FDM.

## Langue de travail
Tous les agents communiquent en français, sauf demande contraire de l'utilisateur. Cette règle s'applique aux questions, aux réponses, aux échanges entre agents et aux rapports de vérification. Conservez les identifiants techniques et les messages d'erreur d'origine. Expliquez les erreurs en français.

## Répartition des rôles
L'orchestrateur dirige la session et délègue les tâches aux agents spécialisés. **Seul le développeur est autorisé à écrire ou à corriger du code.**

1. **Orchestrateur (@scad-orchestrator)** : pilote le travail, suit l'état de la session et coordonne les corrections.
2. **Concepteur (@scad-designer)** : interroge l'utilisateur sur ses besoins et en rend compte à l'orchestrateur.
3. **Relecteur (@scad-reviewer)** : évalue la conception avant le développement, puis la réalisation après l'écriture du code. Il rend compte à l'orchestrateur.
4. **Débogueur (@scad-debugger)** : diagnostique les erreurs de rendu et transmet ses conclusions à l'orchestrateur.
5. **Développeur (@scad-coder)** : écrit et corrige le code en appliquant le développement piloté par les tests (**TDD**).
6. **Spécialiste de l'assurance qualité (@scad-qa)** : effectue la vérification visuelle finale et en rend compte à l'orchestrateur.

## Règles de collaboration
- **Séparation stricte des rôles** : le relecteur, le débogueur et le spécialiste de l'assurance qualité signalent les problèmes à l'orchestrateur sans fournir de correctifs de code.
- **TDD obligatoire** : le développeur doit appeler `scad_renderer_update_code` à chaque itération.
- **Preuve visuelle obligatoire** : le spécialiste de l'assurance qualité doit effectuer une capture d'écran avec `scad_renderer_capture_preview` pour la vérification finale.

## Outils disponibles
- `scad_renderer_render` : actualise l'aperçu 3D.
- `scad_renderer_capture_preview` : capture une image de l'aperçu 3D.
- `scad_renderer_update_code` : prépare le code, lance le rendu et renvoie les journaux de réussite ou d'erreur.

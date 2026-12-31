# PAN ContextLens — Powered by Lemma Vera

ContextLens is an engineering pilot for reading code and mathematical notes in VS Code. Select text and choose **Explain Selection** from the editor context menu or Command Palette. The default chord is Ctrl+Alt+Shift+C on Windows. Change it in **Preferences: Open Keyboard Shortcuts** by searching for Explain Selection.

Install the local pilot with **Extensions: Install from VSIX...** and select the supplied VSIX.

The **ContextLens Blades** view starts in its contributed view container. To dock it on the right, open the Secondary Side Bar and drag the ContextLens view into it, or use VS Code's **Move View** command. The view has five ascending depth controls, a breadcrumb, and up to three children per pinned blade. **PAN ContextLens: Opacity** controls its background. Native VS Code chrome follows the active theme.

Hover is disabled by default. Set **PAN ContextLens: Hover** to enable local catalog hovers. The Explain action works in Restricted Mode with the bundled catalog. Trusted workspaces can opt into definition lookup through installed language services and optional local Kiwix and Lean indexes. Index paths are machine settings. The Kiwix index uses the Dual² pilot's contextlens.kiwix/v1 schema. The Lean index uses contextlens.lean/v1. A hit describes that exact declaration in the supplied environment.

The extension uses the validated v0.2.1 resolver unchanged. The adapter recognizes one LaTeX spelling family of the curated theta identity and preserves the original selection. Other mathematical expressions can remain unresolved. Evidence carries its source classification. The pilot models computational evidence as a classification and has no computation provider.

Only curated catalog references, their evidence classification and display state can be pinned. Editor selections and retrieved evidence are transient. The extension does not send telemetry, upload files, run code, open external links, or execute Lean. The proposed identifier is sireluke.pan-contextlens. This pilot is distributed locally.

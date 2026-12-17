# The 15-second story: a local trifecta found by `uvx raivana scan`, then enforcement allowed -> allowed -> denied.
#   Render locally:  vhs docs/demo.tape          (VHS v2+: brew install vhs, or go install github.com/charmbracelet/vhs@latest)
#   Needs uv on PATH. CI: .github/workflows/demo-gif.yml
Output docs/assets/raivana-demo.gif

Set Shell "bash"
Set FontSize 15
Set Width 1280
Set Height 760
Set Padding 18
Set TypingSpeed 35ms

Hide
Type "source scripts/vhs/demo-env.sh && raivana --version >/dev/null && clear"
Enter
Sleep 8s
Show

Type "uvx raivana scan"
Sleep 300ms
Enter
Sleep 4s

Type "raivana hook export --finding RVN-D35E78CE --install --scope user"
Sleep 300ms
Enter
Sleep 2s

Type "raivana hook simulate --scope user mcp__filesystem__read_text_file mcp__fetch__fetch mcp__fetch__fetch"
Sleep 300ms
Enter
Sleep 5s

// Runs the cases of tests/zh_words.py against the real I18n.swift.
// Usage: words <cases.json>, with the packs in ./Localization and in Languages.
import Foundation

struct Case: Decodable {
  let kind, english, chinese: String
  let term: String?
  let player: String?
  let girl: Bool?
}

let cases = try JSONDecoder().decode(
  [Case].self, from: Data(contentsOf: URL(fileURLWithPath: CommandLine.arguments[1])))
I18n.shared.setLanguage("zh-Hans")
guard !I18n.shared.isEnglish, I18n.shared.isCJK else { fatalError("zh-Hans.json did not load") }

var wrong = 0
func expect(_ got: String, _ item: Case) {
  guard got != item.chinese else { return }
  wrong += 1
  if wrong <= 40 { print("WRONG \(item.kind): \(item.english)\n   got:  \(got)\n   want: \(item.chinese)") }
}
let start = Date()
for item in cases {
  switch item.kind {
  case "app": expect(I18n.ui(item.english), item)
  case "word": expect(I18n.game("emerald", ui: item.english), item)
  case "name": expect(I18n.game("emerald", term: item.term ?? "any", item.english), item)
  default:
    expect(
      I18n.game(
        "emerald", paragraph: item.english, playerName: item.player ?? "HARRY",
        isGirl: item.girl ?? false), item)
  }
}
let seconds = Date().timeIntervalSince(start)

// English stays exactly as the cartridge has it.
I18n.shared.setLanguage("en")
for item in cases where item.kind != "app" {
  let got = I18n.game(
    "emerald", paragraph: item.english, playerName: item.player ?? "HARRY", isGirl: false)
  if got != item.english { wrong += 1; print("CHANGED IN ENGLISH: \(item.english) -> \(got)") }
}
for (system, want) in [
  (["zh-Hans-CN", "en-CN"], "zh-Hans"), (["en-CN", "zh-Hans-CN"], "en"), (["zh-Hant-TW"], "zh-Hans"),
  (["fr-FR", "zh-Hans-FR"], "zh-Hans"), (["ja-JP"], "en"), (["zh-HK"], "zh-Hans"), (["zh"], "zh-Hans"),
] {
  let got = I18n.choose(system, from: ["zh-Hans"]) ?? "en"
  if got != want { wrong += 1; print("SYSTEM \(system): \(got), not \(want)") }
}
print("\(cases.count) cases, \(wrong) wrong, \(String(format: "%.2f", seconds)) s")
exit(wrong == 0 ? 0 : 1)

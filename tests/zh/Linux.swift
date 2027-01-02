// Linux only, for the tests. The app uses Apple's own.
import Foundation
extension URL {
  static var applicationSupportDirectory: URL { URL(fileURLWithPath: ProcessInfo.processInfo.environment["SUPPORT"] ?? "/tmp/support") }
  func startAccessingSecurityScopedResource() -> Bool { false }
  func stopAccessingSecurityScopedResource() {}
}

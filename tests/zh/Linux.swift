// Linux only, for the tests. The app uses Apple's own.
import Foundation
extension URL {
  func startAccessingSecurityScopedResource() -> Bool { false }
  func stopAccessingSecurityScopedResource() {}
}

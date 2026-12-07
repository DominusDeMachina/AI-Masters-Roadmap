import AppKit
import Vision
for path in CommandLine.arguments.dropFirst() {
    autoreleasepool {
        do {
            let url = URL(fileURLWithPath: path)
            guard let image = NSImage(contentsOf: url) else { print("### \(path) ERROR loading"); return }
            var rect = NSRect(origin: .zero, size: image.size)
            guard let cgImage = image.cgImage(forProposedRect: &rect, context: nil, hints: nil) else { print("### \(path) ERROR image"); return }
            let request = VNRecognizeTextRequest()
            request.recognitionLevel = .accurate
            request.usesLanguageCorrection = true
            request.recognitionLanguages = ["bg-BG", "en-US"]
            try VNImageRequestHandler(cgImage: cgImage).perform([request])
            print("### \(path)")
            for result in request.results ?? [] {
                if let candidate = result.topCandidates(1).first { print(candidate.string) }
            }
        } catch { print("### \(path) ERROR \(error)") }
    }
}

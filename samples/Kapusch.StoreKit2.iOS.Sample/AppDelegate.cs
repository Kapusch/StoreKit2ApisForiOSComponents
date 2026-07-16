using Foundation;
using Kapusch.StoreKit2.iOS;
using UIKit;

namespace Kapusch.StoreKit2.iOS.Sample;

[Register("AppDelegate")]
public sealed class AppDelegate : UIApplicationDelegate
{
	private readonly IStoreKit2BillingClient _billingClient = new StoreKit2BillingClient();

	public override UIWindow? Window { get; set; }

	public override bool FinishedLaunching(UIApplication application, NSDictionary? launchOptions)
	{
		Window = new UIWindow(UIScreen.MainScreen.Bounds);

		var viewController = new UIViewController();
		viewController.View!.BackgroundColor = UIColor.SystemBackground;

		var label = new UILabel(viewController.View.Bounds)
		{
			AutoresizingMask = UIViewAutoresizing.FlexibleDimensions,
			Lines = 0,
			Text = $"StoreKit2 sample ready. Client: {_billingClient.GetType().Name}",
			TextAlignment = UITextAlignment.Center,
		};

		viewController.View.AddSubview(label);
		Window.RootViewController = viewController;
		Window.MakeKeyAndVisible();
		return true;
	}
}

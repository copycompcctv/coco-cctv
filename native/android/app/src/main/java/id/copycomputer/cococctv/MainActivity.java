package id.copycomputer.cococctv;

import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
  @Override
  public void onCreate(android.os.Bundle savedInstanceState) {
    registerPlugin(CocoDiscoveryPlugin.class);
    super.onCreate(savedInstanceState);
  }
}

<?php
/**
 * Happy Shot — Fluent Forms Free importer.
 *
 * Creates the two forms the site needs:
 *   1. General inquiry   — Contact page
 *   2. Distributor inquiry — Contact page, Distributor page, Homepage
 *
 * Both are ordinary Fluent Forms Free forms: the owner edits fields, the
 * recipient address and the success message in Fluent Forms → Forms.
 *
 * Run with WP-CLI:  wp eval-file wordpress/setup/import-forms.php
 * Idempotent: an existing form with the same title is reused.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit( 1 );
}

if ( ! class_exists( '\FluentForm\App\Models\Form' ) ) {
	echo "[forms] Fluent Forms is not active — skipped\n";
	exit( 0 );
}

/**
 * Build one Fluent Forms field definition.
 *
 * @param int    $index    Field index.
 * @param string $element  Element key (input_text, input_email, textarea, select, input_name).
 * @param string $name     Input name (no spaces).
 * @param string $label    Visible label.
 * @param bool   $required Required field.
 * @param array  $attrs    Extra attributes.
 * @param array  $settings Extra settings.
 * @return array
 */
function hs_ff_field( $index, $element, $name, $label, $required = false, $attrs = array(), $settings = array() ) {
	$field = array(
		'index'        => $index,
		'element'      => $element,
		'uniqElKey'    => 'el_' . substr( md5( $name ), 0, 7 ),
		'attributes'   => array_merge(
			array(
				'type'        => 'text',
				'name'        => $name,
				'value'       => '',
				'class'       => '',
				'placeholder' => '',
			),
			$attrs
		),
		'settings'     => array_merge(
			array(
				'container_class'   => '',
				'label'             => $label,
				'label_placement'   => '',
				'admin_field_label' => '',
				'help_message'      => '',
				'validation_rules'  => array(
					'required' => array(
						'value'   => (bool) $required,
						'message' => sprintf( '%s is required', $label ),
						'global'  => true,
					),
				),
				'conditional_logics' => array(),
			),
			$settings
		),
		'editor_options' => array(
			'title'      => $label,
			'icon_class' => 'ff-edit-text',
			'template'   => 'inputText',
		),
	);

	if ( 'input_name' === $element ) {
		$field['attributes'] = array_merge(
			array(
				'type'         => 'name',
				'name'         => $name,
				'class'        => '',
				'value'        => '',
				'name_visible' => 'yes',
			),
			$attrs
		);
	}

	return $field;
}

/**
 * Submit button definition.
 *
 * @param string $text Button label.
 * @return array
 */
function hs_ff_submit( $text ) {
	return array(
		'element'    => 'button',
		'attributes' => array(
			'type'  => 'submit',
			'class' => '',
		),
		'settings'   => array(
			'button_ui'    => array(
				'type'    => 'default',
				'text'    => $text,
				'img_url' => '',
			),
			'align'        => 'left',
			'button_size'  => 'md',
			'button_style' => array(
				'backgroundColor' => '#123D2D',
				'color'           => '#ffffff',
				'borderStyle'     => 'solid',
				'borderColor'     => '#123D2D',
				'borderWidth'     => '1px',
				'borderRadius'    => '999px',
				'fontSize'        => '12px',
				'fontWeight'      => '500',
				'paddingLeft'     => '34px',
				'paddingRight'    => '34px',
				'paddingTop'      => '17px',
				'paddingBottom'   => '17px',
			),
		),
	);
}

/**
 * Create (or reuse) a form and store its meta.
 *
 * @param string $title        Form title.
 * @param array  $fields       Field definitions.
 * @param string $submit_label Submit button label.
 * @param array  $meta         Meta key => array value.
 * @return int Form ID.
 */
function hs_ff_create_form( $title, $fields, $submit_label, $meta ) {
	$payload_fields = wp_json_encode(
		array(
			'fields'       => $fields,
			'submitButton' => hs_ff_submit( $submit_label ),
		)
	);

	$existing = \FluentForm\App\Models\Form::where( 'title', $title )->first();
	if ( $existing ) {
		echo "[forms] updating form '{$title}' (id {$existing->id})\n";
		$form_id = (int) $existing->id;
		\FluentForm\App\Models\Form::where( 'id', $form_id )->update(
			array(
				'status'      => 'published',
				'form_fields' => $payload_fields,
			)
		);
	} else {
		$form = \FluentForm\App\Models\Form::create(
			array(
				'title'               => $title,
				'status'              => 'published',
				'appearance_settings' => '',
				'form_fields'         => wp_json_encode(
					array(
						'fields'       => $fields,
						'submitButton' => hs_ff_submit( $submit_label ),
					)
				),
				'has_payment'         => 0,
				'type'                => 'form',
				'conditions'          => '',
				'created_by'          => 1,
			)
		);
		$form_id = (int) $form->id;
		echo "[forms] created form '{$title}' (id {$form_id})\n";
	}

	foreach ( $meta as $key => $value ) {
		$row = \FluentForm\App\Models\FormMeta::where( 'form_id', $form_id )->where( 'meta_key', $key )->first();
		$payload = array(
			'form_id'  => $form_id,
			'meta_key' => $key,
			'value'    => wp_json_encode( $value ),
		);
		if ( $row ) {
			\FluentForm\App\Models\FormMeta::where( 'id', $row->id )->update( $payload );
		} else {
			\FluentForm\App\Models\FormMeta::create( $payload );
		}
	}

	return $form_id;
}

$admin_email = get_option( 'admin_email' );
$site_name   = get_bloginfo( 'name' );

/* ------------------------------------------------------- distributor form */

$distributor_fields = array(
	hs_ff_field( 0, 'input_text', 'full_name', 'Full Name', true ),
	hs_ff_field( 1, 'input_text', 'company_name', 'Company Name', true ),
	hs_ff_field( 2, 'input_text', 'country', 'Country', true ),
	hs_ff_field( 3, 'input_text', 'city', 'City', false ),
	hs_ff_field( 4, 'input_email', 'email', 'Business Email', true, array( 'type' => 'email' ) ),
	hs_ff_field( 5, 'input_text', 'phone', 'Phone Number', false, array( 'type' => 'tel' ) ),
	hs_ff_field(
		6,
		'select',
		'business_type',
		'Business Type',
		true,
		array(),
		array(
			'placeholder'      => 'Select business type',
			'advanced_options' => array(
				array( 'label' => 'Importer', 'value' => 'Importer', 'calc_value' => '' ),
				array( 'label' => 'Distributor', 'value' => 'Distributor', 'calc_value' => '' ),
				array( 'label' => 'Wholesaler', 'value' => 'Wholesaler', 'calc_value' => '' ),
				array( 'label' => 'Retailer', 'value' => 'Retailer', 'calc_value' => '' ),
				array( 'label' => 'HoReCa', 'value' => 'HoReCa', 'calc_value' => '' ),
				array( 'label' => 'Other', 'value' => 'Other', 'calc_value' => '' ),
			),
		)
	),
	hs_ff_field( 7, 'textarea', 'message', 'Message', false, array( 'rows' => 4 ), array( 'rows' => 4 ) ),
);

$distributor_id = hs_ff_create_form(
	'Happy Shot — Distributor Inquiry',
	$distributor_fields,
	'Send Inquiry',
	array(
		'notifications' => array(
			array(
				'id'             => '1',
				'name'           => 'Admin Notification',
				'sendTo'         => array( 'type' => 'email', 'email' => $admin_email, 'field' => '', 'routing' => array() ),
				'fromName'       => $site_name,
				'fromEmail'      => $admin_email,
				'replyTo'        => '{inputs.email}',
				'message'        => '{all_data}',
				'subject'        => 'New distributor inquiry — {inputs.company_name}',
				'enabled'        => true,
				'email_template' => 'boxed',
				'event'          => 'submit',
				'conditionals'   => array(),
			),
		),
		'formSettings'  => array(
			'confirmation' => array(
				'redirectTo'    => 'samePage',
				'messageToShow' => '<p>Thank you — your inquiry has reached the Happy Shot team. We will reply by email.</p>',
				'customPage'    => null,
				'samePage'      => true,
				'event'         => 'submit',
			),
			'layout'       => array(
				'labelPlacement'        => 'top',
				'helpMessagePlacement'  => 'with_label',
				'errorMessagePlacement' => 'inline',
				'cssClassName'          => '',
				'asteriskPlacement'     => 'asterisk-right',
			),
			'restrictions' => array(
				'limitNumberOfEntries' => array( 'enabled' => false, 'numberOfEntries' => 0, 'period' => 'total' ),
				'denyEmptySubmission'  => array( 'enabled' => false ),
			),
		),
	)
);

/* ------------------------------------------------------------ contact form */

$contact_fields = array(
	hs_ff_field( 0, 'input_text', 'full_name', 'Full Name', true ),
	hs_ff_field( 1, 'input_email', 'email', 'Email', true, array( 'type' => 'email' ) ),
	hs_ff_field( 2, 'input_text', 'subject', 'Subject', false ),
	hs_ff_field( 3, 'textarea', 'message', 'Message', true, array( 'rows' => 5 ), array( 'rows' => 5 ) ),
);

$contact_id = hs_ff_create_form(
	'Happy Shot — General Inquiry',
	$contact_fields,
	'Send Message',
	array(
		'notifications' => array(
			array(
				'id'             => '1',
				'name'           => 'Admin Notification',
				'sendTo'         => array( 'type' => 'email', 'email' => $admin_email, 'field' => '', 'routing' => array() ),
				'fromName'       => $site_name,
				'fromEmail'      => $admin_email,
				'replyTo'        => '{inputs.email}',
				'message'        => '{all_data}',
				'subject'        => 'New website message — {inputs.subject}',
				'enabled'        => true,
				'email_template' => 'boxed',
				'event'          => 'submit',
				'conditionals'   => array(),
			),
		),
		'formSettings'  => array(
			'confirmation' => array(
				'redirectTo'    => 'samePage',
				'messageToShow' => '<p>Thank you — your message has been sent. We answer every inquiry.</p>',
				'customPage'    => null,
				'samePage'      => true,
				'event'         => 'submit',
			),
			'layout'       => array(
				'labelPlacement'        => 'top',
				'helpMessagePlacement'  => 'with_label',
				'errorMessagePlacement' => 'inline',
				'cssClassName'          => '',
				'asteriskPlacement'     => 'asterisk-right',
			),
		),
	)
);

/* The page templates reference the distributor form as id 2 and the contact
   form as id 1, so keep those ids stable for a fresh install. */
update_option( 'hs_forms', array( 'contact' => $contact_id, 'distributor' => $distributor_id ), false );
echo "[forms] contact={$contact_id} distributor={$distributor_id}\n";
